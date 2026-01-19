import React, { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = (e) => {
    setFile(e.target.files[0]);
  };

  const handlePredict = async () => {
    if (!file) return alert("Please upload an image");

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    const res = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    setResult(data);
    setLoading(false);
  };

  return (
    <div className="App">
      <h1>COVID-19 X-Ray Classification</h1>

      <input type="file" accept="image/*" onChange={handleUpload} />
      <br />
      <br />
      <button onClick={handlePredict}>Predict</button>

      {loading && <p>Predicting...</p>}

      {result && (
        <div>
          <h2>Result:</h2>
          <p>
            Prediction: <b>{result.prediction}</b>
          </p>
          <p>
            Confidence: <b>{result.confidence}%</b>
          </p>
        </div>
      )}
    </div>
  );
}

export default App;
