from pydantic import BaseModel
from typing import Dict, Any


class ScanResponse(BaseModel):
    mint: str
    symbol: str
    alpha_score: float
    flow: Dict[str, Any]
    social: Dict[str, Any]
    latency: Dict[str, Any]
    flags: list[str]
