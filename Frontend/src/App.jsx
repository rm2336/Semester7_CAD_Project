import { useState, useEffect } from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
import TableViewer from './TableViewer.jsx'

const API_URL = import.meta.env.VITE_API_URL;

function App() {
  const [count, setCount] = useState(0)
  const columns = [
      {key: "id", label: "ID"},
      {key: "name", label: "Name"}
  ];
  const data = [
      {id: 1, name: "Jack"}
  ];
  useEffect(() => {
    fetch(`${API_URL}/recipes/`)
        .then(r => r.json())
        .then(data => console.log("Backend: ", data))
        .catch(err => console.error(err))
  }, [])

  return (
    <>
      <section id="center">
        <div>
          <h1>Food Recipes</h1>
          <p>
            Register to get started.
          </p>
        </div>
        <TableViewer columns={columns} data={data}/>
      </section>
    </>
  )
}

export default App
