from core.inference.social_scanner import SocialScanner


def test_social_scanner_mock():
    ss = SocialScanner()
    res = ss.scan("LATX")
    assert res["mentions"] > 0
    assert 0.0 <= res["social_score"] <= 1.0
