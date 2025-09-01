from flask import Flask, jsonify, request

app = Flask(__name__)

# Example route
@app.route('/')
def home():
    return jsonify({"message": "Hello, Render!"})

# Example POST route
@app.route('/echo', methods=['POST'])
def echo():
    data = request.json
    return jsonify({"you_sent": data})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
