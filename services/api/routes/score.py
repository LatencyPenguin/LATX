from fastapi import APIRouter
from services.api.schemas.scan_request import ScanRequest
from core.pipelines.alpha_pipeline import AlphaPipeline

router = APIRouter()
pipeline = AlphaPipeline()


@router.post("/score")
async def score(req: ScanRequest):
    result = pipeline.run(req.mint, symbol=req.symbol)
    return {
        "mint": result["mint"],
        "symbol": result["symbol"],
        "alpha_score": result["alpha_score"],
        "flags": result["flags"],
    }
