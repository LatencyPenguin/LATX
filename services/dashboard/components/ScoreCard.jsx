import React, { useState } from "react";

export default function ScoreCard() {
  const [score] = useState(0.79);
  const [flags] = useState(["hot", "early", "volatile"]);

  return (
    <div className="lp-card">
      <h2>Latest Alpha Score</h2>
      <div className="lp-score">{(score * 100).toFixed(1)}%</div>
      <div className="lp-flags">
        {flags.map((f) => (
          <span key={f} className="lp-flag">
            {f}
          </span>
        ))}
      </div>
    </div>
  );
}
