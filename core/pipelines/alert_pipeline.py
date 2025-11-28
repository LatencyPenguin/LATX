from __future__ import annotations
from typing import Dict, Any, Callable
from core.pipelines.alpha_pipeline import AlphaPipeline
from core.utils.logger import log


class AlertPipeline:
    """Simple alerting wrapper around AlphaPipeline.

    In a real deployment this would push to Telegram / Discord / etc.
    Here we just call a callback.
    """

    def __init__(self, threshold: float = 0.8) -> None:
        self.threshold = threshold
        self.alpha = AlphaPipeline()

    def run_with_callback(self, mint: str, notify: Callable[[Dict[str, Any]], None]) -> Dict[str, Any]:
        result = self.alpha.run(mint)
        if result["alpha_score"] >= self.threshold:
            log("info", "alert_triggered", mint=mint, score=result["alpha_score"])
            notify(result)
        return result
