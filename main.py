# ==========================================
# RULEAI VERCEL API
# ==========================================

from flask import Flask, request, jsonify
from flask_cors import CORS
from bettervoc import GerarFrase
from thesmarter import GerarFraseV2

app = Flask(__name__)

CORS(app, resources={
    r"/gerar*": {
        "origins": "*"
    }
})

@app.route("/gerar", methods=["POST"])
def responder():

    dados = request.get_json(silent=True)

    if not dados or "prompt" not in dados:
        return jsonify({
            "erro": "Campo prompt obrigatório"
        }), 400

    prompt = dados["prompt"]

    if not isinstance(prompt, str):
        return jsonify({
            "erro": "O prompt precisa ser um texto"
        }), 400

    resposta = GerarFrase(prompt)

    return jsonify({
        "resposta": resposta
    })

@app.route("/gerarv2", methods=["POST"])
def responder_v2():

    dados = request.get_json(silent=True)

    if not dados or "prompt" not in dados:
        return jsonify({
            "erro": "Campo prompt obrigatório"
        }), 400

    prompt = dados["prompt"]

    if not isinstance(prompt, str):
        return jsonify({
            "erro": "O prompt precisa ser um texto"
        }), 400

    resposta = GerarFraseV2(prompt)

    return jsonify({
        "resposta": resposta
    })