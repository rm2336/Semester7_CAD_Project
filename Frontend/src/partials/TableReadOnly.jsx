import { useState } from 'react';

export default function TableViewer({ columns, data, endpoint, requestParameter, requestParameter2, requestParameter3 }) {
    console.log('API Endpoint: ', endpoint);

    const handleChange = (setParameter) => (e) => {
        setParameter(e.target.value);
    };

    // Deleting an item
    const deleteRecord = async(itemId) => {
        try {
            const baseUrl = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");

            const response = await fetch(baseUrl + endpoint + itemId, {
                method: 'DELETE',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    [requestParameter]: Number(itemId)}),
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

    // Updating an item
    const updateRecord = async(itemId) => {
        try {
            const baseUrl = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");
            console.log('Request parameter ', requestParameter);
            console.log('Request parameter 2 ', requestParameter2, ':', parameter1);
            console.log('Request parameter 3 ', requestParameter3, ':', parameter2);

            const response = await fetch(baseUrl + endpoint + itemId, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    [requestParameter]: Number(itemId),
                    [requestParameter2]: parameter1,
                    [requestParameter3]: parameter2,
                })
            });

            if (!response.ok) {
                throw new Error(`Server error: ${response.status}`);
            }

            const result = await response.json();
            console.log('Success', result);

            } catch (error) {
                console.error('Failure: ', error);
            }
    }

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
                    {(Array.isArray(data) ? data : []).map((row) => {
                        return (
                            <>
                        <tr key={row.id}>
                            {columns.map((column) => (
                                <td key={column.key}>{row[column.key]}</td>
                                ))}
                        </tr>
                            </>
                        );
                        })}
                </tbody>
            </table>
        </div>
    )
}

