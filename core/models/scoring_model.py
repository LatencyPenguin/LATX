from __future__ import annotations
from typing import Dict, Any


class ScoringModel:
    """Combine flow, social and latency signals into a single alpha_score."""

    def score(self, flow: Dict[str, Any], social: Dict[str, Any], latency: Dict[str, Any]) -> Dict[str, Any]:
        flow_score = float(flow.get("flow_score", 0.0))
        social_score = float(social.get("social_score", 0.0))
        latency_score = float(latency.get("latency_score", 0.0))

        # weights chosen heuristically; in a real setup these would be learned
        alpha_score = (
            0.45 * flow_score +
            0.35 * social_score +
            0.20 * latency_score
        )

        flags = []
        if alpha_score > 0.8:
            flags.append("hot")
        if latency_score > 0.7:
            flags.append("early")
        if flow.get("sell_count", 0) > flow.get("buy_count", 0):
            flags.append("distribution")

        return {
            "alpha_score": round(alpha_score, 4),
            "flow_score": flow_score,
            "social_score": social_score,
            "latency_score": latency_score,
            "flags": flags,
        }
