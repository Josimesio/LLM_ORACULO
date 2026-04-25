import json
from pathlib import Path
from datetime import datetime

ARQUIVO_HISTORICO = Path("data/historico.json")


class ChatHistory:
    def __init__(self):
        ARQUIVO_HISTORICO.parent.mkdir(parents=True, exist_ok=True)

        if not ARQUIVO_HISTORICO.exists():
            ARQUIVO_HISTORICO.write_text("[]", encoding="utf-8")

    def carregar(self) -> list[dict]:
        try:
            conteudo = ARQUIVO_HISTORICO.read_text(encoding="utf-8")
            return json.loads(conteudo)
        except Exception:
            return []

    def adicionar(self, role: str, content: str) -> None:
        historico = self.carregar()

        historico.append({
            "role": role,
            "content": content,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        ARQUIVO_HISTORICO.write_text(
            json.dumps(historico[-100:], ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

    def limpar(self) -> None:
        ARQUIVO_HISTORICO.write_text("[]", encoding="utf-8")
