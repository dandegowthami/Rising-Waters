import { useEffect, useState } from "react";
import { getFactors, getModelInfo, predictFlood } from "./api";
import Header from "./components/Header.jsx";
import FactorForm from "./components/FactorForm.jsx";
import ResultPanel from "./components/ResultPanel.jsx";
import ModelComparison from "./components/ModelComparison.jsx";

export default function App() {
  const [groups, setGroups] = useState([]);
  const [factors, setFactors] = useState([]);
  const [values, setValues] = useState({});
  const [result, setResult] = useState(null);
  const [modelInfo, setModelInfo] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Load the factor list and model details from the backend
  useEffect(() => {
    getFactors()
      .then((data) => {
        setGroups(data.groups);
        setFactors(data.factors);
        setValues(Object.fromEntries(data.factors.map((f) => [f.key, ""])));
      })
      .catch((e) => setError(e.message + " Start the Flask backend first."));
    getModelInfo().then(setModelInfo).catch(() => {});
  }, []);

  const updateValue = (key, value) => {
    setValues((prev) => ({ ...prev, [key]: value }));
    setResult(null);
  };

  const fillValues = (next) => {
    setValues(next);
    setResult(null);
    setError("");
  };

  const handlePredict = async () => {
    const empty = factors.filter((f) => values[f.key] === "");
    if (empty.length) {
      setError(`Please enter all factors. ${empty.length} still empty.`);
      return;
    }
    const outOfRange = factors.filter((f) => values[f.key] < 0 || values[f.key] > 10);
    if (outOfRange.length) {
      setError(`Values must be from 0 to 10. Check: ${outOfRange.map((f) => f.label).join(", ")}.`);
      return;
    }
    setError("");
    setLoading(true);
    try {
      setResult(await predictFlood(values));
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Header />
      <main className="layout">
        <FactorForm
          groups={groups}
          factors={factors}
          values={values}
          onChange={updateValue}
          onFill={fillValues}
          onPredict={handlePredict}
          loading={loading}
          error={error}
        />
        <ResultPanel result={result} loading={loading} />
      </main>
      {modelInfo && <ModelComparison info={modelInfo} />}
      <footer className="footer">
        Rising Waters · Python, Pandas, NumPy, Scikit-learn, XGBoost, Flask and React
      </footer>
    </>
  );
}
