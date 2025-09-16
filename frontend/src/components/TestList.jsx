import { useEffect, useState } from "react";
import api from "../api";

export default function TestList({ onSelect }) {
  const [tests, setTests] = useState([]);

  useEffect(() => {
    api.get("/tests/")
      .then(res => setTests(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="p-4">
      <h2 className="text-xl font-bold mb-4">Доступные тесты</h2>
      <ul className="space-y-2">
        {tests.map(test => (
          <li key={test.id} className="p-3 border rounded-lg shadow cursor-pointer hover:bg-gray-50"
              onClick={() => onSelect(test.id)}>
            <h3 className="font-semibold">{test.title}</h3>
            <p className="text-sm text-gray-600">{test.description}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}
