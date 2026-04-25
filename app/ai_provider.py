import json
import requests
from .config import Config


class AIProviderError(Exception):
    pass


class AIProvider:
    def gerar_resposta(self, pergunta: str, historico: list[dict] | None = None) -> str:
        if not pergunta or not pergunta.strip():
            raise AIProviderError("A pergunta não pode estar vazia.")

        provider = Config.AI_PROVIDER

        if provider == "ollama":
            return self._gerar_com_ollama(pergunta, historico or [])

        if provider == "openai":
            return self._gerar_com_openai(pergunta, historico or [])

        raise AIProviderError(f"Provider inválido: {provider}")

    def _montar_contexto(self, pergunta: str, historico: list[dict]) -> str:
        contexto = [
            "Você é um assistente técnico, objetivo e prático.",
            "Responda em português do Brasil.",
            "Seja claro, direto e útil.",
            "",
            "Histórico recente:"
        ]

        for item in historico[-6:]:
            papel = item.get("role", "")
            conteudo = item.get("content", "")
            contexto.append(f"{papel}: {conteudo}")

        contexto.append("")
        contexto.append(f"Usuário: {pergunta}")
        contexto.append("Assistente:")

        return "\n".join(contexto)

    def _gerar_com_ollama(self, pergunta: str, historico: list[dict]) -> str:
        prompt = self._montar_contexto(pergunta, historico)

        payload = {
            "model": Config.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = requests.post(Config.OLLAMA_URL, json=payload, timeout=120)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "").strip() or "Não consegui gerar resposta."
        except requests.exceptions.ConnectionError as exc:
            raise AIProviderError(
                "Não consegui conectar ao Ollama. Verifique se o Ollama está instalado e rodando."
            ) from exc
        except requests.exceptions.Timeout as exc:
            raise AIProviderError("O modelo demorou demais para responder.") from exc
        except requests.exceptions.RequestException as exc:
            raise AIProviderError(f"Erro ao chamar Ollama: {exc}") from exc

    def _gerar_com_openai(self, pergunta: str, historico: list[dict]) -> str:
        if not Config.OPENAI_API_KEY:
            raise AIProviderError("OPENAI_API_KEY não configurada no arquivo .env.")

        mensagens = [
            {
                "role": "system",
                "content": "Você é um assistente técnico, objetivo e prático. Responda em português do Brasil."
            }
        ]

        for item in historico[-6:]:
            role = "assistant" if item.get("role") == "Assistente" else "user"
            mensagens.append({"role": role, "content": item.get("content", "")})

        mensagens.append({"role": "user", "content": pergunta})

        payload = {
            "model": Config.OPENAI_MODEL,
            "messages": mensagens
        }

        headers = {
            "Authorization": f"Bearer {Config.OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                data=json.dumps(payload),
                timeout=120
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"].strip()
        except requests.exceptions.RequestException as exc:
            raise AIProviderError(f"Erro ao chamar OpenAI: {exc}") from exc
