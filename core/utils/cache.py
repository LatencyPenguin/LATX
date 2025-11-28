from __future__ import annotations
import time
from typing import Any, Dict, Tuple, Optional

_cache: Dict[str, Tuple[float, Any]] = {}


def cache_get(key: str) -> Optional[Any]:
    now = time.time()
    item = _cache.get(key)
    if not item:
        return None
    expires_at, value = item
    if expires_at < now:
        _cache.pop(key, None)
        return None
    return value


def cache_set(key: str, value: Any, ttl: int = 60) -> None:
    _cache[key] = (time.time() + ttl, value)
