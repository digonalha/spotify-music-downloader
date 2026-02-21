@echo off
REM Script de setup para Spotify Music Downloader no Windows

echo.
echo ======================================================
echo  Setup - Spotify Music Downloader
echo ======================================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo. X Python nao foi encontrado. Por favor, instale Python 3.8+
    echo   https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python encontrado
echo.

REM Verificar FFmpeg
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo. X FFmpeg nao foi encontrado. 
    echo   Instale usando: choco install ffmpeg
    echo   Ou baixe em: https://ffmpeg.org/download.html
    pause
    exit /b 1
)

echo [OK] FFmpeg encontrado
echo.

REM Criar ambiente virtual
echo Criando ambiente virtual...
python -m venv venv
if errorlevel 1 (
    echo. X Erro ao criar ambiente virtual
    pause
    exit /b 1
)

echo [OK] Ambiente virtual criado
echo.

REM Ativar ambiente virtual
echo Ativando ambiente virtual...
call venv\Scripts\activate

REM Instalar dependencias
echo.
echo Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo. X Erro ao instalar dependencias
    pause
    exit /b 1
)

echo.
echo ======================================================
echo [OK] Setup completo!
echo ======================================================
echo.
echo Proximo passo:
echo   1. Ao digitar 'python spotify-music-downloader.py' 
echo      sera solicitado seu Spotify Client ID e Secret
echo.
echo Para obter as credenciais:
echo   1. Acesse: https://developer.spotify.com/dashboard
echo   2. Faca login com sua conta Spotify
echo   3. Crie uma nova App
echo   4. Copie o Client ID e Client Secret
echo.
echo Para usar com variaveis de ambiente (opcional):
echo   setx SPOTIFY_CLIENT_ID seu_client_id
echo   setx SPOTIFY_CLIENT_SECRET seu_client_secret
echo.
pause
