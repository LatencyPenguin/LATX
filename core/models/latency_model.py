from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any
import math
from core.utils.logger import log


@dataclass
class LatencyInput:
    age_seconds: int
    first_liquidity_seconds: int
    social_first_seen_seconds: int


class LatencyModel:
    """Simple latency model.

    Higher when:
    - age is small
    - distance between social ignition and liquidity is small
    """

    def score(self, info: LatencyInput) -> Dict[str, Any]:
        age_term = math.exp(-info.age_seconds / 3600)  # hours
        sync_term = math.exp(
            -abs(info.first_liquidity_seconds - info.social_first_seen_seconds) / 900
        )

        latency_score = 0.6 * age_term + 0.4 * sync_term
        latency_score = float(max(0.0, min(1.0, latency_score)))

        log(
            "info",
            "latency_scored",
            age=info.age_seconds,
            first_liq=info.first_liquidity_seconds,
            first_social=info.social_first_seen_seconds,
            latency_score=latency_score,
        )
        return {"latency_score": latency_score, "age_seconds": info.age_seconds}
