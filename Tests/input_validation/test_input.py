import pytest
from pydantic import ValidationError
from Backend.schemas import IngredientCreate, RecipeCreate, RecipeIngredientCreate

ingredients = [{"ingredient_id": 2, "quantity": 4}]

def test_ingredient_name_must_be_string():
    with pytest.raises(ValidationError):
        IngredientCreate(name=1.4, price=2.0)

def test_ingredient_name_is_required():
    with pytest.raises(ValidationError):
        IngredientCreate(name="", price=2.0)

def test_ingredient_price_must_be_numeric():
    with pytest.raises(ValidationError):
        IngredientCreate(name="Flour", price="Invalid price")

def test_ingredient_price_must_be_positive():
    with pytest.raises(ValidationError):
        IngredientCreate(name="Flour", price=-4.0)

def test_ingredient_price_is_required():
    with pytest.raises(ValidationError):
        IngredientCreate(name="Flour")

def test_ingredient():
    IngredientCreate(name="Flour", price=2.0)

def test_recipe_ingredient_id_must_be_numeric():
    with pytest.raises(ValidationError):
        RecipeIngredientCreate(ingredient_id="Invalid id", quantity=4)

def test_recipe_ingredient_id_must_be_positive():
    with pytest.raises(ValidationError):
        RecipeIngredientCreate(ingredient_id=-1, quantity=4)

def test_recipe_ingredient_id_is_required():
    with pytest.raises(ValidationError):
        RecipeIngredientCreate(quantity=4)

def test_recipe_ingredient_quantity_must_be_numeric():
    with pytest.raises(ValidationError):
        RecipeIngredientCreate(ingredient_id=1, quantity="Invalid quantity")

def test_recipe_ingredient_quantity_must_be_positive():
    with pytest.raises(ValidationError):
        RecipeIngredientCreate(ingredient_id=1, quantity=-2)

def test_recipe_ingredient_quantity_is_required():
    with pytest.raises(ValidationError):
        RecipeIngredientCreate(ingredient_id=1)

def test_recipe_ingredient():
    RecipeIngredientCreate(ingredient_id=1, quantity=4)

def test_recipe_name_must_be_string():
    with pytest.raises(ValidationError):
        RecipeCreate(name=3, description="Very nice", ingredients=ingredients)

def test_recipe_name_is_required():
    with pytest.raises(ValidationError):
        RecipeCreate(name="", description="Very nice", ingredients=ingredients)

def test_recipe_ingredients_are_required():
    with pytest.raises(ValidationError):
        RecipeCreate(name="Bouillabaisse", description="Very nice")

def test_recipe():
    RecipeCreate(name="Bouillabaisse", description="Very nice", ingredients=ingredients)