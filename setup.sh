#!/bin/bash

echo ""
echo "======================================================"
echo "  Setup - Spotify Music Downloader"
echo "======================================================"
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 não foi encontrado."
    echo "  macOS: brew install python3"
    echo "  Linux: sudo apt install python3"
    exit 1
fi

echo "✓ Python encontrado: $(python3 --version)"
echo ""

# Verificar FFmpeg
if ! command -v ffmpeg &> /dev/null; then
    echo "✗ FFmpeg não foi encontrado."
    echo "  macOS: brew install ffmpeg"
    echo "  Linux: sudo apt install ffmpeg"
    exit 1
fi

echo "✓ FFmpeg encontrado"
echo ""

# Criar ambiente virtual
echo "Criando ambiente virtual..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "✗ Erro ao criar ambiente virtual"
    exit 1
fi

echo "✓ Ambiente virtual criado"
echo ""

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
echo "Instalando dependências..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "✗ Erro ao instalar dependências"
    exit 1
fi

echo ""
echo "======================================================"
echo "✓ Setup completo!"
echo "======================================================"
echo ""
echo "Próximo passo:"
echo "  1. Execute: python spotify-music-downloader.py"
echo "  2. Será solicitado seu Spotify Client ID e Secret"
echo ""
echo "Para obter as credenciais:"
echo "  1. Acesse: https://developer.spotify.com/dashboard"
echo "  2. Faça login com sua conta Spotify"
echo "  3. Crie uma nova App"
echo "  4. Copie o Client ID e Client Secret"
echo ""
echo "Para usar com variáveis de ambiente (opcional):"
echo "  export SPOTIFY_CLIENT_ID=seu_client_id"
echo "  export SPOTIFY_CLIENT_SECRET=seu_client_secret"
echo ""
