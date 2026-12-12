from sqlalchemy import inspect

def _row_dict(row):
    mapper = inspect(row).mapper
    return {attr.key: getattr(row, attr.key) for attr in mapper.column_attrs}

def calculate_recipe_cost(data: dict, ingredientData: dict, recipeIngredientsData: dict):
    print(f'Received data: {data}')
    print(f'Received data: {ingredientData}')
    print(f'Received data: {recipeIngredientsData}')
    recipe_rows = [_row_dict(recipe) for recipe in data]
    ingredient_rows = [_row_dict(ingredient) for ingredient in ingredientData]
    link_rows = [_row_dict(link) for link in recipeIngredientsData]

    for recipe in recipe_rows:
        for key, value in recipe.items():
            print(f'Recipe: {recipe}, Key: {key}, Value: {value}')

    for ingredient in ingredient_rows:
        for key, value in ingredient.items():
            print(f'Ingredient: {ingredient}, Key: {key}, Value: {value}')

    for recipe_ingredient in link_rows:
        for key, value in recipe_ingredient.items():
            print(f'Recipe Ingredient: {recipe_ingredient}, Key: {key}, Value: {value}')

    price = {ingredient["id"]: ingredient["price"] for ingredient in ingredient_rows}
    totals = {recipe["id"]: 0.0 for recipe in recipe_rows}

    for link in link_rows:
        unit_price = price.get(link["ingredient_id"], 0.0)
        totals[link["recipe_id"]] = totals.get(link["recipe_id"], 0.0) + unit_price * link["quantity"]

    return [
        {"id": recipe["id"], "name": recipe["name"], "price": totals.get(recipe["id"], 0.0)}
        for recipe in recipe_rows
    ]