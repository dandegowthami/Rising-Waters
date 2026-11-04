// One factor: a number entry box (0 to 10)
export default function FactorInput({ factor, value, onChange }) {
  const id = `f-${factor.key}`;
  const invalid = value !== "" && (value < 0 || value > 10);

  const handle = (raw) => {
    if (raw === "") return onChange(factor.key, "");
    const n = Number(raw);
    if (!Number.isNaN(n)) onChange(factor.key, n);
  };

  return (
    <div className={`factor ${invalid ? "is-invalid" : ""}`}>
      <label htmlFor={id}>{factor.label}</label>
      <input
        id={id}
        type="number"
        min="0"
        max="10"
        step="1"
        inputMode="numeric"
        placeholder="0–10"
        value={value}
        onChange={(e) => handle(e.target.value)}
        className="number"
        aria-invalid={invalid}
      />
    </div>
  );
}
