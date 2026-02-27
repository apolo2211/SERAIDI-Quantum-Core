# run_seraidi.py
# -*- coding: utf-8 -*-
from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import os
import random

app = Flask(__name__)
CORS(app)

# Chemin absolu pour être sûr
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

# Crée le dossier frontend s'il n'existe pas
os.makedirs(FRONTEND_DIR, exist_ok=True)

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

# Route quantique
@app.route('/quantum')
def run_quantum():
    qubits = request.args.get('qubits', 2, type=int)
    qubits = min(max(1, qubits), 4)  # Limite entre 1 et 4
    
    shots = 1024
    results = {}
    
    # Simulation quantique
    for _ in range(shots):
        state = ''.join(str(random.randint(0, 1)) for _ in range(qubits))
        results[state] = results.get(state, 0) + 1
    
    return jsonify({
        "success": True,
        "qubits": qubits,
        "resultat": results,
        "total_shots": shots
    })

# Route pour l'interface
@app.route('/interface')
def interface():
    html_path = os.path.join(FRONTEND_DIR, 'index.html')
    
    # Crée le fichier HTML s'il n'existe pas
    if not os.path.exists(html_path):
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write('''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>SERAIDI Quantum</title>
    <style>
        body { font-family: Arial; background: #1a1a2e; color: white; text-align: center; padding: 50px; }
        .container { max-width: 600px; margin: auto; background: #16213e; padding: 30px; border-radius: 15px; }
        button { background: #00ff87; color: black; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
        input { padding: 10px; margin: 10px; border-radius: 5px; border: none; }
        pre { background: #0f0f1f; padding: 15px; border-radius: 5px; text-align: left; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔮 SERAIDI Quantum</h1>
        <p>Développé par <strong>Apolo</strong> - Ksar El Boukhari</p>
        <p>📧 apolo2211@gmail.com | 📱 +213 675 13 72 84</p>
        
        <div>
            <h3>Calculateur Quantique</h3>
            <input type="number" id="qubits" min="1" max="4" value="2">
            <button onclick="runQuantum()">Exécuter</button>
        </div>
        
        <pre id="result">Cliquez sur Exécuter</pre>
    </div>

    <script>
        async function runQuantum() {
            const qubits = document.getElementById('qubits').value;
            document.getElementById('result').textContent = "Calcul en cours... ⚡";
            
            try {
                const response = await fetch(`/quantum?qubits=${qubits}`);
                const data = await response.json();
                document.getElementById('result').textContent = 
                    JSON.stringify(data, null, 2);
            } catch (error) {
                document.getElementById('result').textContent = "Erreur: " + error;
            }
        }
        
        // Lance automatiquement au chargement
        window.onload = runQuantum;
    </script>
</body>
</html>''')
    
    return send_file(html_path)

# Route de test
@app.route('/test')
def test():
    return jsonify({"test": "OK", "routes": ["/", "/quantum", "/interface", "/test"]})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🌟 SERAIDI QUANTUM CORE")
    print("="*60)
    print(f"📁 Dossier frontend: {FRONTEND_DIR}")
    print("\n✅ Routes disponibles:")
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