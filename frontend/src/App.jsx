import { useState } from "react";
import TestList from "./components/TestList";
import TestDetail from "./components/TestDetail";
import TestResult from "./components/TestResult";

export default function App() {
  const [selectedTestId, setSelectedTestId] = useState(null);
  const [testResult, setTestResult] = useState(null);

  if (testResult) {
    return <TestResult result={testResult} onBack={() => { setTestResult(null); setSelectedTestId(null); }} />;
  }

  if (selectedTestId) {
    return <TestDetail testId={selectedTestId} onFinish={setTestResult} />;
  }

  return <TestList onSelect={setSelectedTestId} />;
}
