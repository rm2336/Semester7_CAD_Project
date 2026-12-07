import { useState } from 'react';

export default function IngredientTable({ columns, data }) {
    return  (
        <div>
            <table>
                <thead>
                    <tr>
                        {columns.map((column) => (
                            <th>
                                {column.label}{' '}
                            </th>
                        ))}
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Placeholder</td>
                    </tr>
                </tbody>
            </table>
        </div>
    )
}

