from sqlalchemy import inspect

recipe_data = []

def calculate_recipe_cost(data: dict, ingredientData: dict):
    print(f'Received data: {data}')
    print(f'Received data: {ingredientData}')
    for recipe in data:
        mapper = inspect(recipe).mapper
        row_dict = {attr.key: getattr(recipe, attr.key) for attr in mapper.column_attrs}
        recipe_data.append(row_dict)

    for recipe in recipe_data:
        for key, value in recipe.items():
            print(f'Recipe: {recipe}, Key: {key}, Value: {value}')
    return 0