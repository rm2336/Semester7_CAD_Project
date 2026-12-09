import { useState } from 'react';

export default function TableViewer({ columns, data }) {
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
                        </tr>
                        ))}
                </tbody>
            </table>
        </div>
    )
}

