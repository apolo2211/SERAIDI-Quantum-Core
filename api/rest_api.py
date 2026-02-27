# api/rest_api.py
# -*- coding: utf-8 -*-
import sys
import os

# Ajoute le dossier parent au chemin Python (CECI RESOUT LE PROBLEME)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify, request
from flask_cors import CORS
from core.quantum_engine import SERAIDIQuantumEngine
from services.email_service import send_email

app = Flask(__name__)
CORS(app)
quantum_engine = SERAIDIQuantumEngine()

@app.route('/')
def home():
    return jsonify({
        "message": "Bienvenue sur l'API de SERAIDI",
        "version": "1.0",
        "creator": "Apolo - Ksar El Boukhari"
    })

@app.route('/api/quantum/run', methods=['POST'])
def run_quantum():
    """Endpoint pour exécuter un calcul quantique."""
    data = request.json
    qubits = data.get('qubits', 2)
    circuit = quantum_engine.create_circuit(qubits)
    result = quantum_engine.run_circuit(circuit)
    return jsonify({"resultat": result})

@app.route('/api/contact', methods=['POST'])
def contact():
    """Reçoit les messages du frontend."""
    data = request.json
    message = data.get('message')
    # Envoyer un email à apolo2211@gmail.com
    send_email("Nouveau message SERAIDI", message)
    return jsonify({"status": "Message envoyé"})

if __name__ == '__main__':
    print("🚀 Démarrage de SERAIDI...")
    print("📡 Serveur disponible sur :")
    print("   → http://localhost:5000")
    print("   → http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)