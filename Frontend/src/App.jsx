import { useState, useEffect } from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
import DefaultLayout from './layouts/DefaultLayout'
import TableViewer from './TableViewer.jsx'
import IngredientForm from './IngredientForm.jsx'
import RecipeForm from './RecipeForm.jsx'
import RecipeViewer from './RecipeViewer.jsx'

//https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md

const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const columns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"},
      {key: "price", label: "Price"}
  ];
  const recipeColumns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"},
      {key: "description", label: "Description"},
  ];

  const recipeViewerColumns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"},
      {key: "description", label: "Description"},
  ];

  const [data, setData] = useState([]);
  const [recipeData, setRecipeData] = useState([]);
  const recipeEndpoint = "/recipes/";
  const ingredientEndpoint = "/ingredients/";

  const fetchIngredients = async() => {
      fetch(`${API_URL}/ingredients/`)
        .then((response) => response.json())
        .then((body) => {
          if (Array.isArray(body)) setData(body);
        })
        .catch(console.error);
  };

  const fetchRecipes = async() => {
    fetch(`${API_URL}/recipes/`)
        .then((response) => response.json())
        .then((body) => {
            if (Array.isArray(body)) setRecipeData(body);
        })
        .catch(console.error);
  };

  useEffect(() => {
    fetchRecipes();
    fetchIngredients();
  }, []);


  return (
    <DefaultLayout>
      <section id="center">
        <div>
          <h1>Food Recipes</h1>
          <p>
            Register to get started.
          </p>
        </div>
        <TableViewer columns={recipeColumns} data={recipeData} endpoint={recipeEndpoint} requestParameter='recipeId' requestParameter2='name' requestParameter3='description'/>
        <IngredientForm onFormSuccess={fetchIngredients}/>
        <TableViewer columns={columns} data={data} endpoint={ingredientEndpoint} requestParameter='ingredientId' requestParameter2='name' requestParameter3='price'/>
        <RecipeForm ingredients={data}/>
        <RecipeViewer columns={recipeViewerColumns} data={recipeData}/>
      </section>
    </DefaultLayout>
  )
}

export default App
