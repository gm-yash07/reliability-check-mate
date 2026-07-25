import json
import urllib.request

base = 'http://127.0.0.1:8001'
with urllib.request.urlopen(base + '/', timeout=20) as response:
    print(response.read().decode())
req = urllib.request.Request(
    base + '/api/analyze',
    data=json.dumps({'question': 'Who invented Python?'}).encode(),
    headers={'Content-Type': 'application/json'},
    method='POST',
)
with urllib.request.urlopen(req, timeout=30) as response:
    print(response.read().decode())
