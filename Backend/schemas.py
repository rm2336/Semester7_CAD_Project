from pydantic import BaseModel, PositiveInt, PositiveFloat, Field
# https://pydantic.dev/docs/validation/2.2/usage/types/string_types/

class RecipeIngredientBase(BaseModel):
    ingredient_id: PositiveInt
    quantity: PositiveInt

class RecipeIngredientCreate(RecipeIngredientBase):
    pass

class RecipeIngredient(RecipeIngredientBase):
    pass

class RecipeBase(BaseModel):
    name: str = Field(min_length=1, strip_whitespace=True)
    description: str | None = Field(default=None, min_length=1, strip_whitespace=True)

class RecipeCreate(RecipeBase):
    ingredients: list[RecipeIngredient] = Field(min_length=1)

class RecipePut(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: PositiveInt

class IngredientBase(BaseModel):
    name: str = Field(min_length=1, strip_whitespace=True)
    price: PositiveFloat

class IngredientCreate(IngredientBase):
    pass

class Ingredient(IngredientBase):
    id: PositiveInt

class Config:
    orm_mode = True