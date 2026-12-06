from pydantic import BaseModel

class RecipeBase(BaseModel):
    name: str
    description: str = None

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int

class IngredientBase(BaseModel):
    name: str
    price: float

class IngredientCreate(IngredientBase):
    pass

class Ingredient(IngredientBase):
    id: int

class RecipeIngredientBase(BaseModel):
    recipe_id = int
    ingredient_id = int
    quantity = int

class RecipeIngredientCreate(RecipeIngredientBase):
    pass

class RecipeIngredient(RecipeIngredientBase):
    pass

class Config:
    orm_mode = True