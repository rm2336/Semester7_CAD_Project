import pytest

import recipe_calculator
from Backend.recipe_calculator import calculate_recipe_cost
from Backend.models import Ingredient, Recipe, Recipe_Ingredient

def test_recipe_calculator_empty_input():
    assert calculate_recipe_cost([], [], []) == []

def test_recipe_calculator_no_ingredients():
    recipe = [Recipe(id=1, name="Empty Plate", description="For test purposes.")]

    assert calculate_recipe_cost(recipe, [], []) == [
        {"id": 1, "name": "Empty Plate", "price": 0}
    ]

def test_recipe_calculator_one_ingredient():
    recipe = [Recipe(id=1, name="Meatballs", description="Not a real dish.")]
    ingredients = [Ingredient(id=1, name="Beef", price=10)]
    junction = [Recipe_Ingredient(recipe_id=1, ingredient_id=1, quantity=5)]

    assert calculate_recipe_cost(recipe, ingredients, junction) == [
        {"id": 1, "name": "Meatballs", "price": 50}
    ]

def test_recipe_calculator_two_ingredients():
    recipe = [Recipe(id=1, name="Cottage Pie", description="Classic dish.")]
    ingredients = [Ingredient(id=1, name="Potatoes", price=2), Ingredient(id=2, name="Beef", price=10)]
    junction = [Recipe_Ingredient(recipe_id=1, ingredient_id=1, quantity=50), Recipe_Ingredient(recipe_id=1, ingredient_id=2, quantity=5)]

    assert calculate_recipe_cost(recipe, ingredients, junction) == [
        {"id": 1, "name": "Cottage Pie", "price": 150}
    ]

def test_recipe_calculator_unknown_ingredient():
    recipe = [Recipe(id=1, name="Cottage Pie", description="Classic dish.")]
    ingredients = [Ingredient(id=1, name="Potatoes", price=2), Ingredient(id=2, name="Beef", price=10)]
    junction = [Recipe_Ingredient(recipe_id=1, ingredient_id=1, quantity=50), Recipe_Ingredient(recipe_id=1, ingredient_id=2, quantity=5),
                Recipe_Ingredient(recipe_id=1, ingredient_id=3, quantity=100)]

    assert calculate_recipe_cost(recipe, ingredients, junction) == [
        {"id": 1, "name": "Cottage Pie", "price": 150}
    ]

