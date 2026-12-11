from sqlalchemy import inspect

recipe_data = []
ingredient_data = []
recipe_ingredients_data = []
recipe_costs = []

def calculate_recipe_cost(data: dict, ingredientData: dict, recipeIngredientsData: dict):
    recipe_costs = []
    print(f'Received data: {data}')
    print(f'Received data: {ingredientData}')
    print(f'Received data: {recipeIngredientsData}')
    # Mitigation for React Strict mode that performs operations twice
    recipe_data.clear()
    ingredient_data.clear()
    recipe_ingredients_data.clear()
    for recipe in data:
        mapper = inspect(recipe).mapper
        row_dict = {attr.key: getattr(recipe, attr.key) for attr in mapper.column_attrs}
        recipe_data.append(row_dict)

    for ingredient in ingredientData:
        mapper = inspect(ingredient).mapper
        row_dict2 = {attr.key: getattr(ingredient, attr.key) for attr in mapper.column_attrs}
        ingredient_data.append(row_dict2)

    for recipe_ingredients in recipeIngredientsData:
        mapper = inspect(recipe_ingredients).mapper
        row_dict3 = {attr.key: getattr(recipe_ingredients, attr.key) for attr in mapper.column_attrs}
        recipe_ingredients_data.append(row_dict3)

    for recipe in recipe_data:
        for key, value in recipe.items():
            print(f'Recipe: {recipe}, Key: {key}, Value: {value}')

    for ingredient in ingredient_data:
        for key, value in ingredient.items():
            print(f'Ingredient: {ingredient}, Key: {key}, Value: {value}')

    for recipe_ingredient in recipe_ingredients_data:
        for key, value in recipe_ingredient.items():
            print(f'Recipe Ingredient: {recipe_ingredient}, Key: {key}, Value: {value}')

    price = {ingredient["id"]: ingredient["price"] for ingredient in ingredient_data}
    totals = {recipe["id"]: 0.0 for recipe in recipe_data}

    for link in recipe_ingredients_data:
        unit_price = price.get(link["ingredient_id"], 0.0)
        totals[link["recipe_id"]] = totals.get(link["recipe_id"], 0.0) + unit_price * link["quantity"]

    return [
        {"id": recipe["id"], "name": recipe["name"], "price": totals.get(recipe["id"], 0.0)}
        for recipe in recipe_data
    ]