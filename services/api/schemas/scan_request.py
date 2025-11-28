from pydantic import BaseModel, Field


class ScanRequest(BaseModel):
    mint: str = Field(..., description="Solana mint address")
    symbol: str | None = Field(None, description="Optional token symbol override")
