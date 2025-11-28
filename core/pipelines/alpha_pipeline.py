from __future__ import annotations
from typing import Dict, Any

from core.inference.flow_analyzer import FlowAnalyzer
from core.inference.social_scanner import SocialScanner
from core.models.latency_model import LatencyModel, LatencyInput
from core.models.scoring_model import ScoringModel
from core.utils.logger import log


class AlphaPipeline:
    """High-level orchestration for a full token scan."""

    def __init__(self) -> None:
        self.flow_analyzer = FlowAnalyzer()
        self.social_scanner = SocialScanner()
        self.latency_model = LatencyModel()
        self.scoring_model = ScoringModel()

    def run(self, mint: str, symbol: str | None = None) -> Dict[str, Any]:
        symbol = symbol or "LATX"

        flow = self.flow_analyzer.analyze(mint)
        social = self.social_scanner.scan(symbol)

        # mock timing info for latency; in a real system this would come from chain
        latency_input = LatencyInput(
            age_seconds=900,
            first_liquidity_seconds=300,
            social_first_seen_seconds=120,
        )
        latency = self.latency_model.score(latency_input)

        combined = self.scoring_model.score(flow, social, latency)

        result: Dict[str, Any] = {
            "mint": mint,
            "symbol": symbol,
            "flow": flow,
            "social": social,
            "latency": latency,
            **combined,
        }

        log("info", "alpha_pipeline_complete", mint=mint, symbol=symbol, alpha=result["alpha_score"])
        return result
