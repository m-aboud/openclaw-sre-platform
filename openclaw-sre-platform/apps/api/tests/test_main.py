from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_healthz():
    response = client.get('/healthz')
    assert response.status_code == 200
    assert response.json()['status'] == 'healthy'

def test_metrics_available():
    response = client.get('/metrics')
    assert response.status_code == 200
    assert 'http_requests_total' in response.text

def test_failure_mode_update():
    response = client.post('/admin/failure-mode', json={'latency_ms': 10, 'error_rate': 0.0, 'dependency_mode': 'healthy'})
    assert response.status_code == 200
    assert response.json()['updated']['latency_ms'] == 10
