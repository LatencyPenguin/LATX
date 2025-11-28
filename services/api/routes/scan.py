from fastapi import APIRouter
from services.api.schemas.scan_request import ScanRequest
from services.api.schemas.scan_response import ScanResponse
from core.pipelines.alpha_pipeline import AlphaPipeline

router = APIRouter()
pipeline = AlphaPipeline()


@router.post("/scan", response_model=ScanResponse)
async def scan(req: ScanRequest):
    result = pipeline.run(req.mint, symbol=req.symbol)
    return ScanResponse(
        mint=result["mint"],
        symbol=result["symbol"],
        alpha_score=result["alpha_score"],
        flow=result["flow"],
        social=result["social"],
        latency=result["latency"],
        flags=result["flags"],
    )
