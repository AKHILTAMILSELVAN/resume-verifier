import React from "react";

function Result({ data }) {
  return (
    <div style={styles.container}>
      <h2>📊 Analysis Result</h2>

      <p>
        <strong>File:</strong> {data.filename}
      </p>

      <div style={styles.barContainer}>
        <div
          style={{
            ...styles.bar,
            width: `${data.score}%`,
          }}
        ></div>
      </div>

      <p style={styles.score}>{data.score}% Match</p>
    </div>
  );
}

const styles = {
  container: {
    marginTop: "20px",
  },
  barContainer: {
    width: "100%",
    height: "20px",
    background: "#ddd",
    borderRadius: "10px",
    overflow: "hidden",
    marginTop: "10px",
  },
  bar: {
    height: "100%",
    background: "#4CAF50",
    transition: "width 0.5s ease-in-out",
  },
  score: {
    marginTop: "10px",
    fontWeight: "bold",
  },
};

export default Result;
