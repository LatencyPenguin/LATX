from core.models.latency_model import LatencyModel, LatencyInput


def test_latency_model_range():
    lm = LatencyModel()
    res = lm.score(LatencyInput(age_seconds=600, first_liquidity_seconds=200, social_first_seen_seconds=150))
    assert 0.0 <= res["latency_score"] <= 1.0
