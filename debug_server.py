from flask import Flask, jsonify, request
from flask_cors import CORS
import sys

app = Flask(__name__)
# Enable CORS for all domains
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/chat', methods=['POST', 'GET'])
def chat():
    print("Received request!", file=sys.stderr)
    return jsonify({"response": "Connection successful! The Flutter app is working CORRECTLY. The issue is in your emsi_chatbot_RAG_flask.py file."})

if __name__ == '__main__':
    print("Starting debug server on port 5001...", file=sys.stderr)
    app.run(host='127.0.0.1', port=5001, debug=True)
