# 🎵 Spotify Music Downloader

Um aplicativo Python que baixa todas as músicas de uma playlist do Spotify através do YouTube Music usando `yt-dlp`.

## ✨ Funcionalidades

- ✅ Conecta à API do Spotify
- ✅ Extrai todas as músicas de uma playlist
- ✅ Busca cada música no YouTube Music
- ✅ Baixa em formato MP3
- ✅ Mostra progresso em tempo real
- ✅ Suporta limite de músicas a baixar
- ✅ Verifica arquivos já existentes

## 📋 Pré-requisitos

### 1. Python 3.8+

Certifique-se de ter Python instalado:
```bash
python --version
```

### 2. FFmpeg

Necessário para converter áudio em MP3:

**Windows:**
```bash
# Usando e choco (recomendado)
choco install ffmpeg

# Ou baixe manualmente em: https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

### 3. Credenciais do Spotify

1. Acesse [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Faça login com sua conta Spotify (crie uma se não tiver)
3. Clique em "Create an App"
4. Aceite os termos e crie a app
5. Você receberá `Client ID` e `Client Secret`

## 🚀 Instalação

### 1. Clone ou baixe o repositório

```bash
cd c:\Users\rodrigo\Projetos
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 🔧 Configuração

### Opção 1: Variáveis de Ambiente (Recomendado)

**Windows (PowerShell):**
```powershell
[System.Environment]::SetEnvironmentVariable("SPOTIFY_CLIENT_ID", "seu_client_id", "User")
[System.Environment]::SetEnvironmentVariable("SPOTIFY_CLIENT_SECRET", "seu_client_secret", "User")
```

**Windows (Command Prompt):**
```cmd
setx SPOTIFY_CLIENT_ID seu_client_id
setx SPOTIFY_CLIENT_SECRET seu_client_secret
```

**Linux/macOS:**
```bash
export SPOTIFY_CLIENT_ID="seu_client_id"
export SPOTIFY_CLIENT_SECRET="seu_client_secret"
```

### Opção 2: Digitar ao Executar

Se não configurar as variáveis de ambiente, o programa vai solicitar as credenciais ao iniciar.

## 📺 Como Usar

### 1. Obtenha o ID da Playlist

- Abra uma playlist no [Spotify Web](https://open.spotify.com)
- Clique no botão de compartilhamento
- Copie o link
- O ID está no final da URL:
  ```
  https://open.spotify.com/playlist/[ESTE_É_O_ID]?si=...
  ```

### 2. Execute o programa

```bash
python spotify-music-downloader.py
```

### 3. Siga as instruções

O programa vai:
1. Pedir suas credenciais (se não estiverem configuradas)
2. Pedir o ID da playlist
3. Pedir o número máximo de músicas (opcional)
4. Começar o download

### Exemplo de Execução

```
============================================================
🎵 Spotify Music Downloader - YouTube Music Edition
============================================================

✓ Conectado ao Spotify
✓ Diretório de downloads: C:\Users\rodrigo\Projetos\downloads

Digital o ID da playlist do Spotify: 37i9dQZF1DX2sUQwZE7QMM

📋 Buscando músicas da playlist: 37i9dQZF1DX2sUQwZE7QMM
✓ 50 músicas encontradas

⏳ Iniciando download de 50 músicas...

[1/50] Blinding Lights - The Weeknd
  ⬇ Baixando: The Weeknd - Blinding Lights.mp3...

[2/50] Industry Baby - Lil Nas X, Jack Harlow
  ⬇ Baixando: Lil Nas X, Jack Harlow - Industry Baby.mp3...

...

✅ Download concluído!
   Sucesso: 48/50
   Falhas: 2/50
   Local: C:\Users\rodrigo\Projetos\downloads
```

## 📁 Estrutura de Arquivos

```
spotify-music-downloader/
├── spotify-music-downloader.py  # Script principal
├── requirements.txt             # Dependências
├── README.md                    # Este arquivo
└── downloads/                   # Pasta onde as músicas serão salvas
    ├── Adele - Hello.mp3
    ├── The Weeknd - Blinding Lights.mp3
    └── ...
```

## ⚙️ Opções Avançadas

### Usar classe diretamente em Python

```python
from spotify_music_downloader import SpotifyMusicDownloader

# Inicializar
downloader = SpotifyMusicDownloader(
    client_id="seu_client_id",
    client_secret="seu_client_secret",
    download_path="minha_musica"
)

# Baixar playlist
downloader.download_playlist("37i9dQZF1DX2sUQwZE7QMM", max_songs=10)

# Obter apenas lista de músicas
tracks = downloader.get_playlist_tracks("37i9dQZF1DX2sUQwZE7QMM")
for track in tracks:
    print(f"{track['name']} - {track['artists']}")
```

## 🐛 Solução de Problemas

### Erro: "InvalidClientError"
- Verifique se suas credenciais do Spotify estão corretas
- Certifique-se de que estão configuradas corretamente nas variáveis de ambiente

### Erro: "ffmpeg not found"
- Instale o FFmpeg (veja pré-requisitos acima)
- Certifique-se de que está no PATH do seu sistema

### Alguns downloads falham
- É normal que algumas músicas não sejam encontradas no YouTube Music
- O programa continua com as próximas
- Tente manualmente para essas músicas

### Downloads lentos
- O programa espera 1 segundo entre downloads para não sobrecarregar
- Verifique sua conexão de internet

## 📝 Licença

Este projeto é fornecido como está. Use por sua conta e risco.

⚠️ **Nota importante:** Respeite os direitos autorais. Use apenas para fins pessoais e privados.

## 🤝 Contribuições

Sinta-se livre para fazer fork, enviar issues ou pull requests!

## 📚 Referências

- [Spotify Web API](https://developer.spotify.com/documentation/web-api)
- [Spotipy Library](https://spotipy.readthedocs.io/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
