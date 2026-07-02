from flask import Flask
from prometheus_client import generate_latest, Counter

app = Flask(__name__)
requests_total = Counter('requests_total', 'Total requests')

@app.route('/health')
def health():
    requests_total.inc()
    return {'status': 'ok'}

@app.route('/metrics')
def metrics():
    return generate_latest()

if __name__ == '__main__':
    app.run(port=5000)
