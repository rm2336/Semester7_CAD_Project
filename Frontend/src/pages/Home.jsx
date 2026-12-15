import { useState, useEffect } from 'react'
import '../styles/Home.css'
import DefaultLayout from '../layouts/DefaultLayout'
import RecipeViewer from '../partials/RecipeViewer.jsx'

export default function Home() {

  const recipeViewerColumns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"},
      {key: "description", label: "Description"},
  ];

  const [recipeData, setRecipeData] = useState([]);

  const API_URL = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");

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
  }, []);

    return (
        <DefaultLayout>
          <section id="center">
            <div>
              <h1>Food Recipes</h1>
              <p>Navigate to "Ingredients" and "Recipes" respectively to manage food data.</p>
              <h2>View available recipes below:</h2>
              <RecipeViewer columns={recipeViewerColumns} data={recipeData}/>
            </div>
          </section>
        </DefaultLayout>
    )
}