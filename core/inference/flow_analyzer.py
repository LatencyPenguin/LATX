import numpy as np
from typing import Dict, Any
from core.utils.solana_rpc import fetch_token_transfers
from core.utils.logger import log


class FlowAnalyzer:
    """Detects early on-chain activity patterns for a token."""

    def analyze(self, mint: str) -> Dict[str, Any]:
        transfers = fetch_token_transfers(mint)
        if not transfers:
            log("warning", "no_transfers", mint=mint)
            return {
                "flow_score": 0.0,
                "buy_count": 0,
                "sell_count": 0,
                "unique_buyers": 0,
            }

        buys = [t for t in transfers if t["type"] == "buy"]
        sells = [t for t in transfers if t["type"] == "sell"]

        buy_count = len(buys)
        sell_count = len(sells)
        unique_buyers = len({t["wallet"] for t in buys})

        # crude velocity metric: more buys vs sells + more unique buyers
        velocity = buy_count / max(1, sell_count + 1)
        diversity = unique_buyers / max(1, buy_count)

        raw_score = velocity * 0.7 + diversity * 0.3
        flow_score = float(np.tanh(raw_score))

        log(
            "info",
            "flow_analyzed",
            mint=mint,
            flow_score=flow_score,
            buys=buy_count,
            sells=sell_count,
            uniq=unique_buyers,
        )

        return {
            "flow_score": flow_score,
            "buy_count": buy_count,
            "sell_count": sell_count,
            "unique_buyers": unique_buyers,
        }
