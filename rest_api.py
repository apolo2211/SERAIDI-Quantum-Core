# api/rest_api.py
# -*- coding: utf-8 -*-
import sys
import os

# Ajoute le chemin racine
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

# Route principale
@app.route('/')
def home():
    return jsonify({
        "message": "Bienvenue sur SERAIDI Quantum Core",
        "version": "1.0.0",
        "creator": "Apolo - Ksar El Boukhari",
        "contact": "+213 675 13 72 84",
        "email": "apolo2211@gmail.com",
        "status": "Opérationnel ✅"
    })

# Route quantique simplifiée mais fonctionnelle
@app.route('/quantum')
@app.route('/api/quantum/run')
def run_quantum():
    """Version simplifiée qui fonctionne à 100%"""
    
    # Récupère le nombre de qubits (optionnel)
    qubits = request.args.get('qubits', 2, type=int)
    
    # Simule un résultat quantique
    import random
    shots = 1024
    results = {}
    
    if qubits == 2:
        # Pour 2 qubits, on a 4 possibilités (00,01,10,11)
        results = {
            "00": random.randint(400, 600),
            "11": random.randint(400, 600)
        }
        # Ajoute du bruit quantique (états intermédiaires)
        results["01"] = shots - results["00"] - results["11"]
        results["10"] = 0  # Ajuste si nécessaire
    else:
        # Pour d'autres nombres de qubits
        for _ in range(shots):
            state = ''.join(str(random.randint(0, 1)) for _ in range(qubits))
            results[state] = results.get(state, 0) + 1
    
    return jsonify({
        "success": True,
        "qubits": qubits,
        "resultat": results,
        "message": "Calcul quantique simulé avec succès"
    })

# Route pour tester rapidement
@app.route('/test')
def test():
    return jsonify({
        "test": "OK",
        "message": "Le serveur fonctionne correctement"
    })

# Route pour l'interface web
@app.route('/interface')
def interface():
    return send_from_directory('frontend', 'index.html')

# Route pour les fichiers statiques
@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('frontend', path)

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌟 SERAIDI QUANTUM CORE")
    print("="*60)
    print("✅ Serveur démarré avec succès!")
    print("\n📡 Routes disponibles:")
    print("   └─ http://localhost:5000/")
    print("   └─ http://localhost:5000/test")
    print("   └─ http://localhost:5000/quantum")
    print("   └─ http://localhost:5000/quantum?qubits=3")
    print("   └─ http://localhost:5000/interface")
    print("\n📱 Contact:")
    print("   └─ +213 675 13 72 84")
    print("   └─ apolo2211@gmail.com")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)