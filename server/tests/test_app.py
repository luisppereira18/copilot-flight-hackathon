import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_predict_endpoint(client):
    response = client.get('/predict?day_of_week=1&airport_id=10135')
    assert response.status_code == 200
    data = response.get_json()
    assert 'delay_probability' in data
    assert 'confidence' in data

def test_airports_endpoint(client):
    response = client.get('/airports')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) > 0