from fastapi.testclient import TestClient
from services.api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_scan_endpoint():
    r = client.post("/scan", json={"mint": "LATX_MOCK_MINT", "symbol": "LATX"})
    assert r.status_code == 200
    body = r.json()
    assert body["mint"] == "LATX_MOCK_MINT"
    assert "alpha_score" in body
