@echo off
echo ==========================================
echo  Projeto AI LLM Chatbot
echo ==========================================
echo.

if not exist .env (
    echo Criando arquivo .env a partir do .env.example...
    copy .env.example .env
)

echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo Iniciando aplicacao...
python app.py

pause
