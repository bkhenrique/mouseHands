@echo off
setlocal enabledelayedexpansion

echo ============================================================
echo INSTALADOR - Mouse Hands
echo ============================================================
echo.

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado.
    echo.
    echo Por favor, instale Python 3.8 ou superior de:
    echo https://www.python.org/downloads/
    echo.
    echo Certifique-se de marcar "Add Python to PATH" durante a instalacao.
    echo.
    pause
    exit /b 1
)

echo Verificando Python...
python --version
echo.

echo Criando ambiente virtual...
python -m venv venv

echo Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo Instalando dependencias...
echo Isso pode levar alguns minutos...
echo.
python -m pip install --upgrade pip
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo ERRO: Falha ao instalar dependencias.
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo INSTALACAO CONCLUIDA COM SUCESSO!
echo ============================================================
echo.
echo Para usar o Mouse Hands:
echo 1. Execute: run.bat
echo.
echo Ou manualmente:
echo 1. Ative o ambiente virtual: venv\Scripts\activate.bat
echo 2. Execute: python main.py
echo.
pause

