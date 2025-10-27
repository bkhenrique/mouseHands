#!/bin/bash

echo "=========================================="
echo "Mouse Hands - Controle de Mouse por Gestos"
echo "=========================================="
echo ""

if [ -d "venv" ]; then
    echo "Ativando ambiente virtual..."
    source venv/bin/activate
    echo "Iniciando aplicacao..."
    echo ""
    python3 main.py
else
    echo "Ambiente virtual nao encontrado."
    echo ""
    echo "Opcoes:"
    echo "1. Execute: ./install.sh"
    echo "2. Ou execute diretamente: python3 main.py"
    echo ""
    echo "Tentando executar diretamente..."
    echo ""
    python3 main.py
fi

