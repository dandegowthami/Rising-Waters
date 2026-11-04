export default function ResultPanel({ result, loading }) {
  if (!result) {
    return (
      <aside className="card result-card placeholder" aria-live="polite">
        <div className="drop" aria-hidden="true">💧</div>
        <h2>{loading ? "Predicting…" : "Result appears here"}</h2>
        <p className="muted">Enter all 20 values and click <strong>Predict flood risk</strong>.</p>
      </aside>
    );
  }

  const flood = result.prediction === 1;
  const { message } = result;

  return (
    <aside className={`card result-card ${flood ? "flood" : "safe"}`} aria-live="polite">
      <div className="verdict">
        <span className="icon" aria-hidden="true">{flood ? "⚠️" : "✅"}</span>
        <h2>{flood ? "Flood likely" : "No flood"}</h2>
        <p className="prob">Flood probability: <strong>{result.probability}%</strong></p>
        <div className="meter" role="img" aria-label={`Flood probability ${result.probability}%`}>
          <span style={{ width: `${result.probability}%` }} />
        </div>
      </div>
      <p className="msg-text">{message.text}</p>
      <ul className="msg-steps">
        {message.steps.map((step) => <li key={step}>{step}</li>)}
      </ul>
    </aside>
  );
}
