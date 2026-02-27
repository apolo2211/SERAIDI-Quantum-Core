# app.py (à la racine, pas dans api/)
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "SERAIDI",
        "contact": "+213 675 13 72 84"
    })

@app.route('/quantum')
def quantum():
    return jsonify({
        "resultat": {"00": 512, "11": 512}
    })

if __name__ == '__main__':
    print("✅ Serveur démarré sur http://localhost:5000")
    print("   → http://localhost:5000/quantum")
    app.run(debug=True, port=5000)