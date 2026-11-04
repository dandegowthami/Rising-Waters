const METRICS = ["Accuracy", "Precision", "Recall", "F1", "ROC-AUC", "CV Accuracy"];

export default function ModelComparison({ info }) {
  return (
    <section className="card models">
      <h2>Model comparison</h2>
      <p className="muted">
        Four classifiers were trained on 40,000 regions and tested on 10,000.{" "}
        <strong>{info.best}</strong> performed best and powers the predictions.
      </p>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Model</th>
              {METRICS.map((m) => <th key={m}>{m}</th>)}
            </tr>
          </thead>
          <tbody>
            {info.comparison.map((row) => (
              <tr key={row.Model} className={row.Model === info.best ? "best" : ""}>
                <td>{row.Model}{row.Model === info.best && <span className="tag">Best</span>}</td>
                {METRICS.map((m) => <td key={m}>{(row[m] * 100).toFixed(1)}%</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
