from flask import Flask, jsonify
from flask import Flask, request, jsonify, redirect
from app.services import shorten_url, redirect_to_url, get_stats

app = Flask(__name__)

@app.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

@app.route('/api/shorten', methods=['POST'])
def api_shorten():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'Missing "url" in request body.'}), 400
    short_code = shorten_url(data['url'])
    short_url = request.host_url + short_code
    return jsonify({'short_code': short_code, 'short_url': short_url}), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_short_code(short_code):
    original_url = redirect_to_url(short_code)
    return redirect(original_url, code=302)

@app.route('/api/stats/<short_code>', methods=['GET'])
def api_stats(short_code):
    stats = get_stats(short_code)
    return jsonify(stats), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)