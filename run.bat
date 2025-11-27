@echo off
REM ==============================
REM Configuración
REM ==============================
set PROJECT_DIR=.
set VENV_DIR=venv
set REQUIREMENTS=requirements.txt
set SCRIPT=audio-monitor.py

REM ==============================
REM Ir al directorio del proyecto
REM ==============================
cd /d "%PROJECT_DIR%"

REM ==============================
REM Crear virtual environment si no existe
REM ==============================
if not exist "%VENV_DIR%" (
    echo Creando virtual environment...
    python -m venv "%VENV_DIR%"
)

REM ==============================
REM Activar virtual environment
REM ==============================
call "%VENV_DIR%\Scripts\activate.bat"

REM ==============================
REM Instalar dependencias si existe requirements.txt
REM ==============================
if exist "%REQUIREMENTS%" (
    echo Instalando dependencias...
    python -m pip install --upgrade pip
    pip install -r "%REQUIREMENTS%"
)

REM ==============================
REM Definir variables de entorno para Telegram
REM ==============================
set TELEGRAM_BOT_TOKEN=XXXXXXXXX
set TELEGRAM_CHAT_ID=XXXXXXXXX

REM ==============================
REM Ejecutar la aplicación
REM ==============================
python "%SCRIPT%"

REM ==============================
REM Mantener la ventana abierta
REM ==============================
pause
