from sqlalchemy import inspect

recipe_data = []
ingredient_data = []

def calculate_recipe_cost(data: dict, ingredientData: dict):
    print(f'Received data: {data}')
    print(f'Received data: {ingredientData}')
    for recipe in data:
        mapper = inspect(recipe).mapper
        row_dict = {attr.key: getattr(recipe, attr.key) for attr in mapper.column_attrs}
        recipe_data.append(row_dict)

    for ingredient in ingredientData:
        mapper = inspect(ingredient).mapper
        row_dict2 = {attr.key: getattr(ingredient, attr.key) for attr in mapper.column_attrs}
        ingredient_data.append(row_dict2)

    for recipe in recipe_data:
        for key, value in recipe.items():
            print(f'Recipe: {recipe}, Key: {key}, Value: {value}')

    for ingredient in ingredient_data:
        for key, value in ingredient.items():
            print(f'Ingredient: {ingredient}, Key: {key}, Value: {value}')
    return 0