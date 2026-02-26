from flask import Flask, request, jsonify, Response
import requests
import os

app = Flask(__name__)

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json'
}

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def proxy(path):
    try:
        target_url = f"https://games.roblox.com/{path}"
        
        if request.query_string:
            target_url += f"?{request.query_string.decode('utf-8')}"
        
        print(f"Прокси запрос к: {target_url}")

        response = requests.get(
            target_url, 
            headers=HEADERS,
            timeout=10
        )

        return Response(
            response.content,
            status=response.status_code,
            headers=dict(response.headers)
        )
        
    except requests.exceptions.Timeout:
        return jsonify({"error": "Timeout connecting to Roblox API"}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Failed to connect to Roblox API"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)