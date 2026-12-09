import { useState, useEffect } from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
import TableViewer from './TableViewer.jsx'
import IngredientForm from './IngredientForm.jsx'
import RecipeForm from './RecipeForm.jsx'

const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const [count, setCount] = useState(0)
  const columns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"},
      {key: "price", label: "Price"}
  ];
  const [data, setData] = useState([]);

  const fetchIngredients = async() => {
      fetch(`${API_URL}/ingredients/`)
        .then((response) => response.json())
        .then((body) => {
          if (Array.isArray(body)) setData(body);
        })
        .catch(console.error);
  };
  useEffect(() => {
    fetch(`${API_URL}/recipes/`)
        .then(r => r.json())
        .then(data => console.log("Backend: ", data))
        .catch(err => console.error(err))
    fetchIngredients();
  }, []);


  return (
    <>
      <section id="center">
        <div>
          <h1>Food Recipes</h1>
          <p>
            Register to get started.
          </p>
        </div>
        <IngredientForm onFormSuccess={fetchIngredients}/>
        <TableViewer columns={columns} data={data}/>
        <RecipeForm ingredients={data}/>
      </section>
    </>
  )
}

export default App
