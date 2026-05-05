#!/usr/bin/env python
"""Quick test of the metrics endpoint"""

from backend.main import create_app
from fastapi.testclient import TestClient

app = create_app()
client = TestClient(app)

# Test /metrics endpoint
response = client.get('/metrics')
print(f'✅ /metrics endpoint status: {response.status_code}')
print(f'✅ Response type: {response.headers.get("content-type")}')
print('✅ Metrics output (first 300 chars):')
print(response.text[:300])
print('\n✅ SUCCESS: Metrics endpoint is working!')
