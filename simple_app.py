# simple_app.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "SERAIDI fonctionne!",
        "statut": "Succès",
        "developpeur": "Apolo - Ksar El Boukhari",
        "contact": "+213 675 13 72 84"
    })

@app.route('/test')
def test():
    return "Connexion établie!"

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 SERAIDI - Serveur de test")
    print("="*50)
    print("📡 Adresses :")
    print("   → http://localhost:5000")
    print("   → http://127.0.0.1:5000")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)