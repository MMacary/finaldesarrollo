from flask import Flask, send_from_directory, request, jsonify
import requests

app = Flask(__name__, static_folder="frontend", static_url_path="")

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'producto.html')

@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/proxy-post', methods=['POST'])
def proxy_post():
    payload = request.get_json(force=True)
    resp = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
    return (resp.content, resp.status_code, {'Content-Type': resp.headers.get('Content-Type', 'application/json')})

if __name__ == '__main__':
    app.run(debug=True)
