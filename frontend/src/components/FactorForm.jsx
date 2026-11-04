import FactorInput from "./FactorInput.jsx";
import { HIGH_RISK, LOW_RISK } from "../data/examples.js";

export default function FactorForm({ groups, factors, values, onChange, onFill, onPredict, loading, error }) {
  const filled = factors.filter((f) => values[f.key] !== "").length;
  const clear = () => onFill(Object.fromEntries(factors.map((f) => [f.key, ""])));

  return (
    <section className="card form-card">
      <div className="form-head">
        <div>
          <h2>Enter conditions</h2>
          <p className="muted">Enter a whole number for each factor: <strong>0</strong> = low risk, <strong>10</strong> = high risk.</p>
        </div>
        <span className="progress">{filled}/{factors.length} entered</span>
      </div>

      <div className="examples">
        <span className="muted">Try an example:</span>
        <button type="button" className="chip" onClick={() => onFill(HIGH_RISK)}>High risk</button>
        <button type="button" className="chip" onClick={() => onFill(LOW_RISK)}>Low risk</button>
        <button type="button" className="chip ghost" onClick={clear}>Clear all</button>
      </div>

      {groups.map((group) => (
        <fieldset key={group} className="group">
          <legend>{group}</legend>
          <div className="factor-grid">
            {factors
              .filter((f) => f.group === group)
              .map((f) => (
                <FactorInput key={f.key} factor={f} value={values[f.key]} onChange={onChange} />
              ))}
          </div>
        </fieldset>
      ))}

      {error && <p className="error" role="alert">{error}</p>}

      <button type="button" className="predict" onClick={onPredict} disabled={loading || !factors.length}>
        {loading ? "Predicting…" : "Predict flood risk"}
      </button>
    </section>
  );
}
