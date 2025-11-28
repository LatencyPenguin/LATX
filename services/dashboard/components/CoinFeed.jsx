import React from "react";

const MOCK = [
  { symbol: "LATX", score: 0.82 },
  { symbol: "PING", score: 0.74 },
];

export default function CoinFeed() {
  return (
    <div className="lp-card">
      <h2>Recent Scans</h2>
      <ul className="lp-list">
        {MOCK.map((c) => (
          <li key={c.symbol}>
            <strong>{c.symbol}</strong>
            <span>{(c.score * 100).toFixed(1)}%</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
