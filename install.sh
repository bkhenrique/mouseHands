#!/bin/bash

echo "=== Instalador Mouse Hands ==="
echo ""

if ! command -v python3 &> /dev/null
then
    echo "Erro: Python 3 nao encontrado. Por favor, instale Python 3.8 ou superior."
    exit 1
fi

echo "Python 3 encontrado: $(python3 --version)"
echo ""

echo "Criando ambiente virtual..."
python3 -m venv venv

echo "Ativando ambiente virtual..."
source venv/bin/activate

echo "Instalando dependencias..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "=== Instalacao concluida! ==="
echo ""
echo "Para usar o Mouse Hands:"
echo "1. Ative o ambiente virtual: source venv/bin/activate"
echo "2. Execute: python main.py"
echo ""

