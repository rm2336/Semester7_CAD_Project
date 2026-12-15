import { useState, useEffect } from 'react'
import '../styles/Home.css'
import DefaultLayout from '../layouts/DefaultLayout'
import TableReadOnly from '../partials/TableReadOnly.jsx'
import TableViewer from '../partials/TableViewer.jsx'
import RecipeForm from '../partials/RecipeForm.jsx'

export default function Recipes() {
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

  const API_URL = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");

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
              <h1>Recipes</h1>
            </div>
            <RecipeForm ingredients={data}/>
            <TableViewer columns={recipeColumns} data={recipeData} endpoint={recipeEndpoint} requestParameter='recipeId' requestParameter2='name' requestParameter3='description'/>
          </section>
        </DefaultLayout>
)
}