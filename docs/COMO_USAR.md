# Como usar o Projeto AI LLM Chatbot

## Passo 1 - Instalar o Ollama

Acesse:

```text
https://ollama.com
```

Instale normalmente.

---

## Passo 2 - Baixar um modelo

No terminal:

```bash
ollama pull llama3.2
```

---

## Passo 3 - Testar o modelo

```bash
ollama run llama3.2
```

Digite uma pergunta qualquer.

---

## Passo 4 - Rodar o projeto

Dentro da pasta do projeto:

```bash
pip install -r requirements.txt
python app.py
```

Abra:

```text
http://127.0.0.1:5000
```

---

## Erro comum

### Erro: conexão recusada com Ollama

Significa que o Ollama não está rodando.

Abra o Ollama ou rode:

```bash
ollama serve
```

---

## Ideias para evoluir

- Adicionar login
- Adicionar banco SQLite
- Criar upload de PDF
- Criar RAG com documentos
- Criar integração com Oracle
- Criar agente para leitura de CSV
- Criar dashboard de uso
