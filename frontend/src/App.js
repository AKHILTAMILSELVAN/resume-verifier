import React, { useState } from "react";
import Upload from "./Upload";
import Result from "./Result";

function App() {
  const [result, setResult] = useState(null);

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <h1 style={styles.title}>🚀 Resume Analyzer</h1>
        <p style={styles.subtitle}>
          Upload your resume and check job match score
        </p>

        <Upload setResult={setResult} />
        {result && <Result data={result} />}
      </div>
    </div>
  );
}

const styles = {
  container: {
    height: "100vh",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    background: "#f4f6f8",
  },
  card: {
    background: "white",
    padding: "30px",
    borderRadius: "12px",
    width: "400px",
    boxShadow: "0 8px 20px rgba(0,0,0,0.1)",
    textAlign: "center",
  },
  title: {
    marginBottom: "10px",
  },
  subtitle: {
    fontSize: "14px",
    color: "#666",
    marginBottom: "20px",
  },
};

export default App;
