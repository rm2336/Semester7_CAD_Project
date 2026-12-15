import { useState, useEffect } from 'react';

export default function TableViewer({ columns, data, endpoint, requestParameter, requestParameter2, requestParameter3 }) {
    //console.log('API Endpoint: ', endpoint);
    //console.log('Data: ', data);
    const [tableData, setTableData] = useState(data);
    const [editingRow, setEditingRow] = useState(0);
    const [itemId, setItemId] = useState(0);
    const [parameter1, setParameter1] = useState('');
    const [parameter2, setParameter2] = useState('');

    useEffect(() => {
        setTableData(data);
    }, [data]);

    const handleChange = (setParameter) => (e) => {
        setParameter(e.target.value);
    };

    // Fetching data
    const getRecords = async() => {
        const baseUrl = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");
        fetch(baseUrl + endpoint)
        .then((response) => response.json())
        .then((body) => {
            if (Array.isArray(body)) setTableData(body);
        })
        .catch(console.error);
    }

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

            setEditingRow(0);
            getRecords();

        } catch (error) {
            console.error('Failure: ', error);
        }
    };

    // Updating an item
    const updateRecord = async(itemId) => {
        try {
            setItemId(itemId)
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

            setEditingRow(0);
            setParameter1('');
            setParameter2('');
            getRecords();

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
                    {(Array.isArray(tableData) ? tableData : []).map((row) => {
                        const isEditing = editingRow === row.id;
                        return (
                            <>
                        <tr key={row.id}>
                            {columns.map((column) => (
                                <td key={column.key}>{row[column.key]}</td>
                                ))}
                                <td>
                                    <button onClick={() => deleteRecord(row.id)}>Delete</button>
                                </td>
                                <td>
                                    <button onClick={() => setEditingRow(row.id)}>Edit</button>
                                </td>
                        </tr>
                        {isEditing && (
                            <tr style={{color: 'blue'}}>
                                <td>Editing ID {row.id}</td>
                                <td><input form="edit-row-form" name="parameter1" value={parameter1} onChange={handleChange(setParameter1)}/></td>
                                <td><input form="edit-row-form" name="parameter2" value={parameter2} onChange={handleChange(setParameter2)}/></td>
                                <td><button type="submit" onClick={() => updateRecord(row.id)}>Confirm</button></td>
                            </tr>
                            )}
                            </>
                        );
                        })}
                </tbody>
            </table>
        </div>
    )
}

