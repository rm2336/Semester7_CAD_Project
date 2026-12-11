import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker, declarative_base

from .database import SessionLocal, engine
from . import models, schemas, recipe_calculator

# Get the database URL
DATABASE_URL = os.environ["DATABASE_URL"]

# Store prices in below variable
recipe_prices = []

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
models.Base.metadata.create_all(bind=engine)

# Instantiate the FastAPI application
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Fetch the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Define API endpoints
@app.get("/")
def get_root():
    return {"message": "Welcome to my recipe app!"}

@app.get("/recipes/", response_model=list[schemas.Recipe])
def get_recipes(skip: int=0, limit: int=50, db: Session=Depends(get_db)):
    recipes = db.query(models.Recipe).offset(skip).limit(limit).all()
    ingredients = db.query(models.Ingredient).offset(skip).limit(limit).all()
    recipe_ingredients = db.query(models.Recipe_Ingredient).offset(skip).limit(limit).all()
    # Activate custom library
    recipe_prices = recipe_calculator.calculate_recipe_cost(recipes, ingredients, recipe_ingredients)
    print(f'Recipe prices: {recipe_prices}')
    return recipes

@app.get("/prices/")
def get_prices(skip: int=0, limit: int=50, db: Session=Depends(get_db)):
    return recipe_prices
@app.get("/ingredients/", response_model=list[schemas.Ingredient])
def get_ingredients(skip: int=0, limit: int=50, db: Session=Depends(get_db)):
    ingredients = db.query(models.Ingredient).offset(skip).limit(limit).all()
    return ingredients

@app.get("/recipes/{recipeId}", response_model = schemas.Recipe)
def get_recipe(recipeId: int, db: Session=Depends(get_db)):
    recipe = db.query(models.Recipe).filter(models.Recipe.id == recipeId).first()
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found.")

@app.get("/ingredients/{ingredientId}", response_model = schemas.Ingredient)
def get_ingredient(ingredientId: int, db: Session=Depends(get_db)):
    ingredient = db.query(models.Ingredient).filter(models.Ingredient.id == ingredientId).first()
    if ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found.")

@app.get("/recipes/{recipeId}/ingredients", response_model = list[schemas.Ingredient])
def get_recipe_ingredients(recipeId: int, db: Session=Depends(get_db)):
    ingredients = (db.query(models.Recipe).join(models.Recipe_Ingredient, models.Recipe_Ingredient.recipe_id)
              .filter(models.Recipe_Ingredient.recipe_id == recipeId ))
    return ingredients

@app.get("/recipes/{recipeId}/ingredients/{ingredientId}", response_model = schemas.Ingredient)
def get_recipe_ingredient(recipeId: int, ingredientId: int, db: Session=Depends(get_db)):
    ingredient = (db.query(models.Recipe).join(models.Recipe_Ingredient, models.Recipe_Ingredient.recipe_id)
                .filter(models.Recipe_Ingredient.recipe_id == recipeId)
                .filter(models.Ingredient.id == ingredientId).first())
    if ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found.")

@app.post("/recipes/", response_model=schemas.Recipe)
def post_recipe(recipe: schemas.RecipeCreate, db: Session = Depends(get_db)):
    #https://pydantic.dev/docs/validation/dev/api/pydantic/base_model/#pydantic.BaseModel.model_dump
    # Model dump helps split the data into chunks that are individually compatible with the two tables
    data = recipe.model_dump()
    # remove data incompatible with the recipe table
    ingredients = data.pop("ingredients")
    db_recipe = models.Recipe(**data)
    db.add(db_recipe)
    db.flush()
    for item in ingredients:
        db.add(models.Recipe_Ingredient(
            recipe_id=db_recipe.id,
            ingredient_id = item["ingredient_id"],
            quantity = item["quantity"]
        ))
    db.commit()
    db.refresh(db_recipe)
    return db_recipe

@app.post("/ingredients/", response_model=schemas.Ingredient)
def post_ingredient(ingredient: schemas.IngredientCreate, db: Session = Depends(get_db)):
    db_ingredient = models.Ingredient(**ingredient.dict())
    db.add(db_ingredient)
    db.commit()
    db.refresh(db_ingredient)
    return db_ingredient

@app.put("/recipes/{recipeId}")
def put_recipe(recipeId: int, recipe: schemas.RecipeCreate, db: Session=Depends(get_db)):
    db_item = db.query(models.Recipe).filter(models.Recipe.id == recipeId).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Recipe not found.")
    for field, value in recipe.dict().items():
        setattr(db_item, field, value)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.put("/ingredients/{ingredientId}")
def put_ingredient(ingredientId: int, ingredient: schemas.IngredientCreate, db: Session=Depends(get_db)):
    db_ingredient = db.query(models.Ingredient).filter(models.Ingredient.id == ingredientId).first()
    if db_ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found.")
    for field, value in ingredient.dict().items():
        setattr(db_ingredient, field, value)
    db.commit()
    db.refresh(db_ingredient)
    return db_ingredient

@app.delete("/recipes/{recipeId}")
def delete_recipe(recipeId: int, db: Session=Depends(get_db)):
    recipe = db.query(models.Recipe).filter(models.Recipe.id == recipeId).first()
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found.")
    # Delete any rows in the recipe_ingredients table containing the passed recipeId
    db.query(models.Recipe_Ingredient).filter(
        models.Recipe_Ingredient.recipe_id == recipeId
    ).delete()
    db.delete(recipe)
    db.commit()
    return {"message": "Recipe successfully deleted."}

@app.delete("/ingredients/{ingredientId}")
def delete_ingredient(ingredientId: int, db: Session=Depends(get_db)):
    ingredient = db.query(models.Ingredient).filter(models.Ingredient.id == ingredientId).first()
    if ingredient is None:
        raise HTTPException(status_code=404, detail="Ingredient not found.")
    # Only delete if no recipes are associated with the ingredient
    recipes = db.query(models.Recipe_Ingredient).filter(
        models.Recipe_Ingredient.ingredient_id == ingredientId
    ).first()
    print(recipes)
    if recipes is None:
        db.query(models.Recipe_Ingredient).filter(models.Recipe_Ingredient.ingredient_id == ingredientId).delete()
    else:
        raise HTTPException(status_code=404, detail="Ingredient cannot be deleted as there are recipes currently listing it.")
    db.delete(ingredient)
    db.commit()
    return {"message": "Ingredient successfully deleted."}

message = get_root()
print(message["message"])

