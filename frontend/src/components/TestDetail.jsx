import { useEffect, useState } from "react";
import api from "../api";

export default function TestDetail({ testId, onFinish }) {
  const [test, setTest] = useState(null);
  const [answers, setAnswers] = useState({}); // questionId -> [optionIds]

  useEffect(() => {
    api.get(`/tests/${testId}/`)
      .then(res => setTest(res.data))
      .catch(err => console.error(err));
  }, [testId]);

  if (!test) return <p>Загрузка...</p>;

  const toggleAnswer = (questionId, optionId) => {
    setAnswers(prev => {
      const current = prev[questionId] || [];
      if (current.includes(optionId)) {
        return { ...prev, [questionId]: current.filter(id => id !== optionId) };
      }
      return { ...prev, [questionId]: [...current, optionId] };
    });
  };

  const submitTest = () => {
    const payload = {
      test_id: test.id,
      user_id: 1, // ⚠️ временно захардкожено, потом подставим авторизацию
      answers: Object.entries(answers).map(([qId, optionIds]) => ({
        question_id: parseInt(qId),
        chosen_option_ids: optionIds
      }))
    };

    api.post("/submit/", payload)
      .then(res => onFinish(res.data))
      .catch(err => console.error(err));
  };

  return (
    <div className="p-4">
      <h2 className="text-xl font-bold mb-2">{test.title}</h2>
      <p className="mb-4 text-gray-700">{test.description}</p>

      {test.questions.map(q => (
        <div key={q.id} className="mb-6">
          <p className="font-medium mb-2">{q.text}</p>
          {q.answer_options.map(opt => (
            <label key={opt.id} className="flex items-center space-x-2 mb-1 cursor-pointer">
              <input
                type="checkbox"
                checked={answers[q.id]?.includes(opt.id) || false}
                onChange={() => toggleAnswer(q.id, opt.id)}
              />
              <span>{opt.text}</span>
            </label>
          ))}
        </div>
      ))}

      <button
        onClick={submitTest}
        className="px-4 py-2 bg-blue-600 text-white rounded-lg shadow hover:bg-blue-700"
      >
        Отправить
      </button>
    </div>
  );
}
