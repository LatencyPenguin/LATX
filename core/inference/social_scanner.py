from __future__ import annotations
from typing import Dict, Any, List
from core.utils.cache import cache_get, cache_set
from core.utils.logger import log


class SocialScanner:
    """Mock social scanner.

    In production this would ingest an aggregated feed from Twitter / Telegram / etc.
    Here we generate deterministic pseudo-data so the rest of the system is testable.
    """

    def scan(self, symbol: str) -> Dict[str, Any]:
        cache_key = f"social:{symbol}"
        cached = cache_get(cache_key)
        if cached:
            return cached

        tweets = self._mock_tweets(symbol)
        mentions = len(tweets)
        authority = sum(t["author_score"] for t in tweets) / max(1, mentions)

        intensity = min(1.0, (mentions * authority) / 100.0)
        social_score = intensity ** 0.8

        result = {
            "mentions": mentions,
            "avg_authority": authority,
            "social_score": social_score,
        }
        cache_set(cache_key, result, ttl=45)

        log(
            "info",
            "social_scanned",
            symbol=symbol,
            mentions=mentions,
            social_score=social_score,
        )
        return result

    def _mock_tweets(self, symbol: str) -> List[Dict[str, Any]]:
        base = symbol.upper()
        return [
            {"text": f"{base} is cooking", "author_score": 12},
            {"text": f"early entry on {base}?", "author_score": 8},
            {"text": f"{base} looks like real alpha", "author_score": 20},
            {"text": f"ngl {base} flow looks strong", "author_score": 15},
        ]
