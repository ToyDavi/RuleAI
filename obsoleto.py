#@app.route("/gerar", methods=["POST"])
#def gerar():
#    try:
#        data = request.get_json(silent=True) or {}
#        prompt = data.get("prompt", "")
# 
#        if not isinstance(prompt, str) or prompt.strip() == "":
#            return jsonify({"erro": "prompt vazio"}), 400
# 
#        resposta = GerarFrase(prompt)
#        return jsonify({"resposta": resposta})
#    except Exception as e:
#        return jsonify({"erro": "erro interno", "detalhes": str(e)}), 500
 
 
#if __name__ == "__main__":
#    app.run(host="0.0.0.0", port=porta)