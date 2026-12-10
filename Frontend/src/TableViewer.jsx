import { useState } from 'react';

export default function TableViewer({ columns, data, endpoint }) {
    console.log('API Endpoint: ', endpoint);

    // Deleting an item
    const deleteRecord = async(itemId) => {
        try {
            const baseUrl = import.meta.env.VITE_API_URL;

            const response = await fetch(baseUrl + endpoint, {
                method: 'DELETE',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    recipeId: itemId}),
                });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const result = await response.json();
            console.log('Success', result);

        } catch (error) {
            console.error('Failure: ', error);
        }
    };

    return  (
        <div>
            <table>
                <thead>
                    <tr>
                        {columns.map((column) => (
                            <th key={column.key}>{column.label}</th>
                        ))}
                    </tr>
                </thead>
                <tbody>
                    {(Array.isArray(data) ? data : []).map((row) => (
                        <tr key={row.id}>
                            {columns.map((column) => (
                                <td key={column.key}>{row[column.key]}</td>
                                ))}
                                <td>
                                    <button>Delete</button>
                                </td>
                        </tr>
                        ))}
                </tbody>
            </table>
        </div>
    )
}

