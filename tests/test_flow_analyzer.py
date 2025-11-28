from core.inference.flow_analyzer import FlowAnalyzer


def test_flow_analyzer_basic():
    fa = FlowAnalyzer()
    out = fa.analyze("LATX_MOCK_MINT")
    assert "flow_score" in out
    assert out["buy_count"] + out["sell_count"] > 0
