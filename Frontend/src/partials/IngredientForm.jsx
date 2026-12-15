import { useState } from 'react';

export default function IngredientForm( {onFormSuccess} ) {
    const [formData, setFormData] = useState({
        name: '',
        price: '',
    });

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: value,
        }));
    };

    const [status, setStatus] = useState('idle');   //
    const [errorMessage, setErrorMessage] = useState('');

    // submitting form to /ingredients/
    const handleSubmit = async (e) => {
        e.preventDefault();
        setStatus('submitting');

        try {
            const baseUrl = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");

            const response = await fetch(baseUrl + "/ingredients/", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData),
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const result = await response.json();
            console.log('Success', result);

            setStatus('success');
            setFormData({name: '', price: ''});
            setErrorMessage('');
            if (onFormSuccess) {
                onFormSuccess();
            }
        } catch (error) {
            console.error('Failure: ', error);
            setStatus('error');
            setErrorMessage(error.message || 'Error occurred.');
        }
    };

    return (
        <div>
            <h2>Add Ingredient</h2>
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
                <label>Price</label>
                <input
                    type="number"
                    step="0.01"
                    id="price"
                    name="price"
                    value={formData.price}
                    onChange={handleChange}
                    placeholder="Enter price"
                    required
                    disabled={status === 'submitting'}
                />
                <button type="submit" disabled={status === 'submitting'}>
                    {status === 'submitting' ? 'Pending...' : 'Submit'}
                </button>
                {status === 'success' && <p>Ingredient added to list.</p>}
                {status === 'error' && <p>Error: {errorMessage}</p>}
            </form>
        </div>
    )
}