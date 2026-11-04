// All calls to the Flask backend
async function request(path, options) {
  const res = await fetch(`/api${path}`, options);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || "Could not reach the prediction server.");
  return data;
}

export const getFactors = () => request("/factors");
export const getModelInfo = () => request("/model");
export const predictFlood = (values) =>
  request("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(values),
  });
