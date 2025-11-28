# 🐧 Latency Penguin AI

**Autonomous Intelligence for Solana Memecoins**  
Real-time on-chain flow, social signal detection and early alpha scoring.

Latency Penguin AI is an experimental research project that explores how far you can
push *latency* as an edge in hyper-speculative Solana memecoins.

The goal is simple:

> See the good stuff earlier than the herd –  
> and ignore 99% of noisy garbage.

---

## ✨ Key Ideas

- **Product first, token later.**  
  The public `$LATX` token is planned, but only after the core engine is battle‑tested.

- **On-chain + social fusion.**  
  Pure chart-based systems react too late.  
  Pure social tools get farmed and gamed.  
  Latency Penguin combines both.

- **Latency as a first‑class signal.**  
  The system explicitly models *when* the signal appeared relative to liquidity,
  early holders and social ignition.

---

## 🧩 High-Level Architecture

```text
                 +---------------------------+
                 |   Social Scanner (X / TG) |
                 +---------------------------+
                               |
                               v
+-----------------+      +------------------+
|  Solana RPC     | ---> |  Flow Analyzer   |
+-----------------+      +------------------+
                               |
                               v
                       +------------------+
                       |  Latency Model   |
                       +------------------+
                               |
                               v
                       +----------------------+
                       |  Scoring Engine      |
                       +----------------------+
                               |
                               v
                      +-----------------------+
                      |  API / Dash / Alerts  |
                      +-----------------------+
```

Each box is a separate module with its own tests and can be run in isolation.

---

## 📦 Repository Layout

```text
core/            # signal detection, models, pipelines
services/        # API, worker, dashboard
data/            # mock data & fixtures
experiments/     # notebooks and research snippets
docs/            # deep dives into design choices
tests/           # pytest-style tests
```

See [`docs/architecture.md`](docs/architecture.md) for the detailed diagram.

---

## 🔍 Core Modules

### `core/inference/flow_analyzer.py`

Pulls recent on-chain activity for a mint and extracts quick‑to‑compute features:

- buy / sell velocity  
- unique buyers vs repeat wallets  
- early concentration of size  
- basic “is this already over?” heuristics

It deliberately avoids heavy ML here – the priority is **speed**.

### `core/inference/social_scanner.py`

Consumes a pre-normalised firehose (Twitter / Telegram / Discord) and turns it into:

- mention counts
- account quality scores
- meme-intensity metrics
- “who started it” traces

In the public repo we only ship a mocked implementation so that the rest of the
system can be explored without private keys or paid APIs.

### `core/models/latency_model.py`

Turns raw features into a *latency‑aware* score:

- early signals are rewarded exponentially
- stale signals decay aggressively
- over-crowded, late narratives are penalised

The output is a number `0.0 – 1.0` that says *“how alive is this thing right now”*.

### `core/models/scoring_model.py`

Fuses everything together into a single `alpha_score`:

```python
alpha_score = f(
    flow_score,
    social_score,
    latency_score,
    risk_flags
)
```

---

## 🌐 API Service

The API is a small FastAPI app in `services/api/`.

Available endpoints:

- `GET /health` – sanity check
- `POST /scan` – run a full scan for a mint or symbol
- `POST /score` – return only the scoring output

Example request:

```bash
curl -X POST http://localhost:8787/scan \
  -H "Content-Type: application/json" \
  -d '{"mint": "7xKX...LATX"}'
```

Example response (truncated):

```json
{
  "mint": "7xKX...LATX",
  "flow": {
    "flow_score": 0.73,
    "buy_count": 182,
    "sell_count": 41,
    "unique_buyers": 129
  },
  "social": {
    "mentions": 57,
    "social_score": 0.81
  },
  "latency": {
    "latency_score": 0.66,
    "age_seconds": 942
  },
  "alpha_score": 0.79,
  "flags": ["hot", "early", "volatile"]
}
```

---

## 📊 Dashboard

The dashboard in `services/dashboard/` is a tiny React app that shows:

- recent scans
- alpha scores
- simple mini‑charts of flow vs social over time

It is intentionally lightweight – the goal is to make it easy to understand how the
engine thinks, not to replace a full trading terminal.

---

## 🧪 Experiments

Jupyter notebooks in `experiments/` explore questions like:

- *Does early social really lead on-chain flow?*
- *How quickly does alpha decay after first liquidity?*
- *What patterns precede classic “top tick” entries?*

These notebooks are not required to run the system, but they show how the heuristics
were derived.

---

## 🛠 Local Development

```bash
# clone
git clone https://github.com/your-org/latency-penguin-ai.git
cd latency-penguin-ai

# create venv (optional)
python -m venv .venv
source .venv/bin/activate

# install Python deps
pip install -r requirements.txt

# run tests
pytest

# run API
uvicorn services.api.main:app --reload --port 8787
```

(Dependencies are intentionally minimal so the repo is easy to explore.)

---

## ⚠️ Disclaimer

This project is **research code**.  
It is not a trading bot, not financial advice and not a guarantee of profit.

Use it to study behaviour, build intuition and experiment – **not** to YOLO size.

---

## ⭐ About Latency Penguin

Latency Penguin AI is built for Solana degens who care more about milliseconds than narratives.  
Product first. Token `$LATX` later, from the official account only.
