import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'ok'

def test_shorten_and_redirect(client):
    long_url = 'https://www.example.com/page'
    res = client.post('/api/shorten', json={'url': long_url})
    data = res.get_json()
    assert res.status_code == 201
    assert 'short_code' in data

    short_code = data['short_code']
    redirect_res = client.get(f'/{short_code}', follow_redirects=False)
    assert redirect_res.status_code == 302
    assert redirect_res.headers['Location'] == long_url

def test_invalid_url(client):
    res = client.post('/api/shorten', json={'url': 'invalid-url'})
    assert res.status_code == 400

def test_stats(client):
    long_url = 'https://www.example.com/page2'
    res = client.post('/api/shorten', json={'url': long_url})
    short_code = res.get_json()['short_code']

    client.get(f'/{short_code}')

    stats_res = client.get(f'/api/stats/{short_code}')
    stats_data = stats_res.get_json()

    assert stats_res.status_code == 200
    assert stats_data['url'] == long_url
    assert stats_data['clicks'] == 1
    assert 'created_at' in stats_data

def test_not_found_short_code(client):
    res = client.get('/api/stats/unknown123')
    assert res.status_code == 404
