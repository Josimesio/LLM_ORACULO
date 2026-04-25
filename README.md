# Projeto AI LLM Chatbot

Projeto completo de chatbot com IA usando LLM, feito em Python com Flask.

Por padrão, ele usa **Ollama local**, ou seja, roda no seu computador sem precisar pagar API externa.

Também deixei suporte opcional para **OpenAI**, caso você queira configurar depois.

---

## O que este projeto faz

- Abre uma tela web de chat
- Envia perguntas para um modelo LLM
- Usa Ollama local por padrão
- Permite trocar o modelo pelo arquivo `.env`
- Salva histórico simples da conversa em JSON
- Tem estrutura limpa para evoluir depois

---

## Tecnologias usadas

- Python 3.10+
- Flask
- Requests
- Python-dotenv
- Ollama

---

## Estrutura do projeto

```text
projeto-ai-llm-chatbot/
├── app/
│   ├── static/
│   │   ├── script.js
│   │   └── style.css
│   ├── templates/
│   │   └── index.html
│   ├── ai_provider.py
│   ├── config.py
│   ├── history.py
│   └── routes.py
├── data/
│   └── historico.json
├── docs/
│   └── COMO_USAR.md
├── .env.example
├── app.py
├── requirements.txt
├── executar.bat
└── README.md
```

---

## Instalação rápida

### 1. Instale o Python

Use Python 3.10 ou superior.

Verifique:

```bash
python --version
```

---

### 2. Instale o Ollama

Baixe e instale:

```text
https://ollama.com
```

Depois instale um modelo:

```bash
ollama pull llama3.2
```

Teste:

```bash
ollama run llama3.2
```

---

### 3. Configure o projeto

Copie o arquivo de exemplo:

```bash
copy .env.example .env
```

Ou no Linux/Mac:

```bash
cp .env.example .env
```

---

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

---

### 5. Execute

```bash
python app.py
```

Acesse no navegador:

```text
http://127.0.0.1:5000
```

---

## Execução no Windows

Você também pode executar usando:

```bash
executar.bat
```

---

## Configuração do `.env`

```env
AI_PROVIDER=ollama
OLLAMA_URL=http://localhost:11434/api/generate
OLLAMA_MODEL=llama3.2
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
APP_SECRET_KEY=troque-esta-chave
```

---

## Como trocar o modelo Ollama

Exemplo usando Mistral:

```bash
ollama pull mistral
```

Depois altere no `.env`:

```env
OLLAMA_MODEL=mistral
```

---

## Observação importante

Este projeto é uma base funcional e simples. Ele não usa banco de dados, autenticação ou controle de usuários.

É ideal para:

- Estudos de IA
- Protótipo de chatbot interno
- Base para Oráculo Caseiro
- Testes com LLM local
- Evolução para RAG com documentos
