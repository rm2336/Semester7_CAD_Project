from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, unique=True)
    description = Column(String, index=True)

class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, unique=True)
    price = Column(Float)

class Recipe_Ingredient(Base):
    __tablename__ = "recipe_ingredients"

    ingredient_id = Column(Integer, primary_key=True)
    recipe_id = Column(Integer, primary_key=True, index=True)
    quantity =  Column(Integer)


