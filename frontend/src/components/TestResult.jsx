export default function TestResult({ result, onBack }) {
  return (
    <div className="p-4 text-center">
      <h2 className="text-2xl font-bold mb-4">Результат теста</h2>
      <p className="text-lg">Вы набрали <span className="font-bold">{result.score}</span> баллов</p>
      <p className="text-gray-600 mt-2">Пройдено: {new Date(result.completed_at).toLocaleString()}</p>
      <button
        onClick={onBack}
        className="mt-6 px-4 py-2 bg-green-600 text-white rounded-lg shadow hover:bg-green-700"
      >
        Назад к тестам
      </button>
    </div>
  );
}
