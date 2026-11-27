from fastapi.testclient import TestClient
from api.main import app

def test_health():
    with TestClient(app) as c:
        assert c.get("/health").json()["status"]=="ok"

def test_dashboard():
    with TestClient(app) as c:
        r=c.get("/")
        assert r.status_code==200 and "Diagnostic overview" in r.text
