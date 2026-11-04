export default function Header() {
  return (
    <header className="hero">
      <div className="hero-inner">
        <p className="eyebrow">Machine Learning Flood Prediction System</p>
        <h1>Rising Waters</h1>
        <p className="hero-text">
          Enter the rainfall and environmental conditions of an area, and the model predicts
          whether a flood is likely and what to do about it.
        </p>
      </div>
      <svg className="wave" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0,50 C240,95 480,5 720,50 C960,95 1200,5 1440,50 L1440,90 L0,90 Z" />
      </svg>
    </header>
  );
}
