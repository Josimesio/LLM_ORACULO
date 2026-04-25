from flask import Flask, jsonify, render_template, request
from .ai_provider import AIProvider, AIProviderError
from .config import Config
from .history import ChatHistory


def create_app():
    app = Flask(__name__)
    app.secret_key = Config.APP_SECRET_KEY

    ai_provider = AIProvider()
    history = ChatHistory()

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            provider=Config.AI_PROVIDER,
            model=Config.OLLAMA_MODEL if Config.AI_PROVIDER == "ollama" else Config.OPENAI_MODEL
        )

    @app.route("/api/chat", methods=["POST"])
    def chat():
        data = request.get_json(silent=True) or {}
        pergunta = data.get("message", "").strip()

        if not pergunta:
            return jsonify({"error": "Mensagem vazia."}), 400

        try:
            historico = history.carregar()
            resposta = ai_provider.gerar_resposta(pergunta, historico)

            history.adicionar("Usuário", pergunta)
            history.adicionar("Assistente", resposta)

            return jsonify({"answer": resposta})

        except AIProviderError as e:
            return jsonify({"error": str(e)}), 500
        except Exception as e:
            return jsonify({"error": f"Erro inesperado: {e}"}), 500

    @app.route("/api/history", methods=["GET"])
    def get_history():
        return jsonify(history.carregar())

    @app.route("/api/history", methods=["DELETE"])
    def clear_history():
        history.limpar()
        return jsonify({"message": "Histórico limpo com sucesso."})

    return app
