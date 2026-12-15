import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Home from "./pages/Home.jsx"
import Ingredients from "./pages/Ingredients.jsx"
import Recipes from "./pages/Recipes.jsx"


//https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md

export default function App() {
  return (
      <BrowserRouter>
        <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/ingredients" element={<Ingredients />} />
            <Route path="/recipes" element={<Recipes />} />
        </Routes>
    </BrowserRouter>
  )
}

