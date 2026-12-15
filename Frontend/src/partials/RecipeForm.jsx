import { useState, useEffect } from 'react';

export default function RecipeForm({ onFormSuccess, ingredients = [] }) {
    const [formData, setFormData] = useState({
        name: '',
        description: '',
    });
    const [selectedIngredients, setSelectedIngredients] = useState([]);
    const [searchTerm, setSearchTerm] = useState('');

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: value,
        }));
    };

    const searchIngredients = (e) => {
        setSearchTerm(e.target.value);
    };

    const [status, setStatus] = useState('idle');
    const [errorMessage, setErrorMessage] = useState('');
    const searchResults = ingredients.filter((result) =>
        result.name.toLowerCase().includes(searchTerm.toLowerCase())
        );
    console.log("Ingredients passed to RecipeForm: ", ingredients)
    console.log("Search results: ", searchResults);

    // submitting form to /recipes/
    const handleSubmit = async (e) => {
        e.preventDefault();
        setStatus('submitting');

        try {
            const baseUrl = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");

            const response = await fetch(baseUrl + "/recipes/", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    name: formData.name,
                    description: formData.description,
                    ingredients: selectedIngredients.map((item) => ({
                        ingredient_id: item.ingredientId,
                        quantity: Number(item.quantity),
                    })),
                }),
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const result = await response.json();
            console.log('Success', result);

            setStatus('success');
            setFormData({name: '', price: ''});
            setErrorMessage('');
            if(onFormSuccess) {
                onFormSuccess();
            }
        } catch (error) {
            console.error('Failure: ', error);
            setStatus('error');
            setErrorMessage(error.message || 'Error occurred.');
        }
    };

    // ticking an ingredient checkbox
    const handleCheckbox = (ingredientId) => (e) => {
        if (e.target.checked) {
            setSelectedIngredients((prev) =>
            [...prev, { ingredientId, quantity: '' }]);
        } else {
            setSelectedIngredients((prev) =>
                prev.filter((item) => item.ingredientId !== ingredientId)
            );
        }
    }

    // modifying ingredient quantity
    const handleNumberInput = (ingredientId) => (e) => {
        const quantity = e.target.value;
        setSelectedIngredients((prev) =>
        prev.map((item) =>
            item.ingredientId === ingredientId
            ? { ...item, quantity }
            : item
            )
        );
    }

    useEffect(() => {
        console.log('Selected ingredients: ', selectedIngredients);
    }, [selectedIngredients]);

    return (
        <div>
            <h2>Add Recipe</h2>
            <form onSubmit={handleSubmit}>
                <label>Name</label>
                <input
                    type="text"
                    id="name"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    placeholder="Enter name"
                    required
                    disabled={status === 'submitting'}
                />
                <label for="description">Description</label>
                <input
                    type="text"
                    id="description"
                    name="description"
                    value={formData.description}
                    onChange={handleChange}
                    placeholders="Enter description"
                    required
                    disabled={status === 'submitting'}
                />
                <button type="submit">Submit</button>
                {status === 'success' && <p>Recipe added to list.</p>}
                {status === 'error' && <p>Error: {errorMessage}</p>}
            </form>
            <input type="text" min="0" id="query" name="query" value={searchTerm} onChange={searchIngredients}  placeholder="Search ingredients"/>
            <ul>
                {searchResults.map((item) => (
                    <li key={item.id}><label for={item.name}>{item.name}</label>
                        <input type="checkbox" onChange={handleCheckbox(item.id)} id={item.name}
                        checked={selectedIngredients.some((selected) => selected.ingredientId === item.id)} />
                        <input type="number" placeholder="Quantity" onChange={handleNumberInput(item.id)}/>
                    </li>
                ))}
            </ul>
        </div>
    )
}