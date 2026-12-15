import { useState, useEffect } from 'react'
import '../styles/Home.css'
import DefaultLayout from '../layouts/DefaultLayout'
import TableViewer from '../partials/TableViewer.jsx'
import IngredientForm from '../partials/IngredientForm.jsx'

export default function Ingredients() {
      const columns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"},
      {key: "price", label: "Price"}
  ];

  const [data, setData] = useState([]);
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


  useEffect(() => {
    fetchIngredients();
  }, []);

return (
        <DefaultLayout>
          <section id="center">
            <div>
              <h1>Recipe Ingredients</h1>
            </div>
            <IngredientForm onFormSuccess={fetchIngredients}/>
            <TableViewer columns={columns} data={data} endpoint={ingredientEndpoint} requestParameter='ingredientId' requestParameter2='name' requestParameter3='price'/>
          </section>
        </DefaultLayout>
)

}