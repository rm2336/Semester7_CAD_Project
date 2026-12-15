import { useState, useEffect } from 'react';

export default function TableViewer({ columns, data }) {

  const [priceData, setPriceData] = useState('')
  const priceById = Object.fromEntries(
      (Array.isArray(priceData) ? priceData : []).map((item) => [item.id, item.price])
  );

  useEffect(() => {
      const API_URL = (import.meta.env.VITE_API_URL ?? "").replace(/\/+$/, "");
    fetch(`${API_URL}/prices/`)
        .then((response) => response.json())
        .then((body) => {
            if (Array.isArray(body)) setPriceData(body);
        })
        .catch(console.error);
  }, []);

    return  (
        <div>
            <table>
                <thead>
                    <tr>
                        {columns.map((column) => (
                            <th key={column.key}>{column.label}</th>
                        ))}
                        <th>Price</th>
                    </tr>
                </thead>
                <tbody>
                    {(Array.isArray(data) ? data : []).map((row) => (
                        <tr key={row.id}>
                            {columns.map((column) => (
                                <td key={column.key}>{row[column.key]}</td>
                                ))}
                                <td>{priceById[row.id] ?? ""}</td>
                        </tr>
                        ))}
                </tbody>
            </table>
        </div>
    )
}

