@echo off
setlocal enabledelayedexpansion

echo ============================================================
echo Mouse Hands - Controle de Mouse por Gestos
echo ============================================================
echo.

if exist "venv\Scripts\activate.bat" (
    echo Ativando ambiente virtual...
    call venv\Scripts\activate.bat
    echo.
    echo Iniciando aplicacao...
    echo.
    python main.py
) else (
    echo ERRO: Ambiente virtual nao encontrado.
    echo.
    echo Por favor, execute primeiro:
    echo   install.bat
    echo.
    echo Ou instale as dependencias manualmente:
    echo   pip install -r requirements.txt
    echo.
    echo Tentando executar diretamente...
    echo.
    python main.py
)

echo.
echo Programa encerrado.
pause

