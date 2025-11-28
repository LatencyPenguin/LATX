import React from "react";
import { createRoot } from "react-dom/client";
import FlowChart from "./components/FlowChart";
import ScoreCard from "./components/ScoreCard";
import CoinFeed from "./components/CoinFeed";
import "./styles/dashboard.css";

function App() {
  return (
    <div className="lp-root">
      <header className="lp-header">
        <h1>Latency Penguin AI</h1>
        <p>Autonomous intelligence for Solana memecoins.</p>
      </header>
      <main className="lp-main">
        <section className="lp-main-left">
          <ScoreCard />
          <CoinFeed />
        </section>
        <section className="lp-main-right">
          <FlowChart />
        </section>
      </main>
    </div>
  );
}

const root = createRoot(document.getElementById("root"));
root.render(<App />);
