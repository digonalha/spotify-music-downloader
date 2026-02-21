import os
import sys
import time
from pathlib import Path
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials, SpotifyOAuth
import yt_dlp
from urllib.parse import quote

class SpotifyMusicDownloader:
    def __init__(self, client_id, client_secret, download_path="downloads", use_oauth=False):
        """
        Inicializa o downloader de música do Spotify.
        
        Args:
            client_id: ID da aplicação do Spotify
            client_secret: Secret da aplicação do Spotify
            download_path: Caminho para salvar as músicas
            use_oauth: Se True, usa OAuth para acessar dados do usuário (para músicas curtidas)
        """
        # Configurar Spotify com autenticação apropriada
        if use_oauth:
            # OAuth requer um redirect_uri configurado no Spotify Dashboard
            # Certifique-se de adicionar exatamente isto no Spotify Dashboard:
            # http://127.0.0.1:8888/callback
            auth_manager = SpotifyOAuth(
                client_id=client_id,
                client_secret=client_secret,
                redirect_uri="http://127.0.0.1:8888/callback",
                scope="user-library-read",
                cache_path=".cache-spotify"
            )
            self.sp = spotipy.Spotify(auth_manager=auth_manager)
        else:
            # Client Credentials para playlists públicas
            auth_manager = SpotifyClientCredentials(
                client_id=client_id,
                client_secret=client_secret
            )
            self.sp = spotipy.Spotify(auth_manager=auth_manager)
        
        # Criar diretório de downloads
        self.download_path = Path(download_path)
        self.download_path.mkdir(exist_ok=True)
        
        print(f"✓ Conectado ao Spotify")
        print(f"✓ Diretório de downloads: {self.download_path.absolute()}")
    
    def get_playlist_tracks(self, playlist_id):
        """
        Obtém todas as músicas de uma playlist do Spotify.
        
        Args:
            playlist_id: ID da playlist do Spotify
            
        Returns:
            Lista de dicionários com info das músicas
        """
        print(f"\n📋 Buscando músicas da playlist: {playlist_id}")
        
        tracks = []
        offset = 0
        limit = 50
        
        try:
            while True:
                results = self.sp.playlist_tracks(
                    playlist_id=playlist_id,
                    offset=offset,
                    limit=limit
                )
                
                if len(results['items']) == 0:
                    break
                
                for item in results['items']:
                    if item['track']:
                        track = item['track']
                        artists = ', '.join([artist['name'] for artist in track['artists']])
                        tracks.append({
                            'name': track['name'],
                            'artists': artists,
                            'search_query': f"{track['name']} {artists}"
                        })
                
                offset += limit
                
                if results['next'] is None:
                    break
            
            print(f"✓ {len(tracks)} músicas encontradas")
            return tracks
        
        except spotipy.exceptions.SpotifyException as e:
            print(f"✗ Erro ao buscar playlist: {e}")
            sys.exit(1)
    
    def get_liked_tracks(self):
        """
        Obtém todas as músicas curtidas do usuário.
        
        Returns:
            Lista de dicionários com info das músicas
        """
        print(f"\n📋 Buscando suas músicas curtidas...")
        
        tracks = []
        offset = 0
        limit = 50
        
        try:
            while True:
                results = self.sp.current_user_saved_tracks(
                    offset=offset,
                    limit=limit
                )
                
                if len(results['items']) == 0:
                    break
                
                for item in results['items']:
                    if item['track']:
                        track = item['track']
                        artists = ', '.join([artist['name'] for artist in track['artists']])
                        tracks.append({
                            'name': track['name'],
                            'artists': artists,
                            'search_query': f"{track['name']} {artists}"
                        })
                
                offset += limit
                
                if results['next'] is None:
                    break
            
            print(f"✓ {len(tracks)} músicas curtidas encontradas")
            return tracks
        
        except spotipy.exceptions.SpotifyException as e:
            print(f"✗ Erro ao buscar músicas curtidas: {e}")
            sys.exit(1)
    
    def _format_filename(self, artists, song_name):
        """
        Formata o nome do arquivo com case correto.
        
        Args:
            artists: String com nomes de artistas
            song_name: Nome da música
            
        Returns:
            Nome do arquivo formatado corretamente
        """
        # Caracteres inválidos em nomes de arquivo (Windows)
        invalid_chars = '<>:"|\\/?*'
        
        # Formatar título da música (title case - primeira letra de cada palavra maiúscula)
        formatted_song = song_name #.strip().title()
        
        # Formatar artistas com vírgula e espaço
        artist_list = [a.strip() for a in artists.split(',')]
        formatted_artists = ', '.join(artist_list)
        
        # Montar nome do arquivo
        filename = f"{formatted_artists} - {formatted_song}"
        
        # Remover apenas caracteres realmente inválidos
        filename = "".join(c for c in filename if c not in invalid_chars)
        
        # Limpar espaços extras
        filename = " ".join(filename.split())
        
        return filename
    
    def download_music(self, search_query, artist, output_filename):
        """
        Busca e baixa uma música do YouTube Music usando yt-dlp.
        
        Args:
            search_query: Termo de busca para o YouTube Music
            artist: Nome do artista
            output_filename: Nome do arquivo para salvar
            
        Returns:
            True se conseguiu baixar, False caso contrário
        """
        try:
            # Configurar yt-dlp para YouTube Music
            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': str(self.download_path / output_filename),
                'quiet': False,
                'no_warnings': False,
                'socket_timeout': 30,
            }
            
            # Buscar no YouTube Music
            search_url = f"ytsearch1:{search_query}"
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"  ⬇ Baixando: {output_filename[:50]}...")
                info = ydl.extract_info(search_url, download=True)
                return True
        
        except Exception as e:
            print(f"  ✗ Erro ao baixar '{output_filename}': {str(e)[:100]}")
            return False
    
    def download_playlist(self, playlist_id, max_songs=None):
        """
        Baixa todas as músicas de uma playlist do Spotify.
        
        Args:
            playlist_id: ID da playlist
            max_songs: Número máximo de músicas a baixar (None = todas)
        """
        # Obter músicas da playlist
        tracks = self.get_playlist_tracks(playlist_id)
        
        if max_songs:
            tracks = tracks[:max_songs]
        
        total = len(tracks)
        print(f"\n⏳ Iniciando download de {total} músicas...\n")
        
        successful = 0
        failed = 0
        
        for idx, track in enumerate(tracks, 1):
            print(f"[{idx}/{total}] {track['name']} - {track['artists']}")
            
            # Sanitizar nome do arquivo com case correto
            filename = self._format_filename(track['artists'], track['name'])
            
            # Verificar se já existe
            filepath = self.download_path / filename
            if filepath.exists():
                print(f"  ✓ Já existe no disco")
                successful += 1
                continue
            
            # Tentar baixar
            if self.download_music(track['search_query'], track['artists'], filename):
                successful += 1
            else:
                failed += 1
            
            # Pequeno delay para não sobrecarregar a API
            time.sleep(1)
        
        print(f"\n✅ Download concluído!")
        print(f"   Sucesso: {successful}/{total}")
        print(f"   Falhas: {failed}/{total}")
        print(f"   Local: {self.download_path.absolute()}")
    
    def download_liked_tracks(self, max_songs=None):
        """
        Baixa todas as músicas curtidas do usuário.
        
        Args:
            max_songs: Número máximo de músicas a baixar (None = todas)
        """
        # Obter músicas curtidas
        tracks = self.get_liked_tracks()
        
        if max_songs:
            tracks = tracks[:max_songs]
        
        total = len(tracks)
        print(f"\n⏳ Iniciando download de {total} músicas...\n")
        
        successful = 0
        failed = 0
        
        for idx, track in enumerate(tracks, 1):
            print(f"[{idx}/{total}] {track['name']} - {track['artists']}")
            
            # Sanitizar nome do arquivo com case correto
            filename = self._format_filename(track['artists'], track['name'])
            
            # Verificar se já existe
            filepath = self.download_path / filename
            if filepath.exists():
                print(f"  ✓ Já existe no disco")
                successful += 1
                continue
            
            # Tentar baixar
            if self.download_music(track['search_query'], track['artists'], filename):
                successful += 1
            else:
                failed += 1
            
            # Pequeno delay para não sobrecarregar a API
            time.sleep(1)
        
        print(f"\n✅ Download concluído!")
        print(f"   Sucesso: {successful}/{total}")
        print(f"   Falhas: {failed}/{total}")
        print(f"   Local: {self.download_path.absolute()}")


def main():
    """
    Função principal do aplicativo.
    Solicita credenciais do Spotify e ID da playlist ou se quer baixar músicas curtidas.
    """
    print("="*60)
    print("🎵 Spotify Music Downloader - YouTube Music Edition")
    print("="*60)
    
    # Menu de opções
    print("\nO que você deseja fazer?")
    print("  1. Baixar uma playlist específica")
    print("  2. Baixar minhas músicas curtidas")
    
    escolha = input("\nDigite a opção (1 ou 2): ").strip()
    
    # Verificar se as credenciais estão em variáveis de ambiente
    client_id = os.getenv('SPOTIFY_CLIENT_ID')
    client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
    
    if not client_id or not client_secret:
        print("\n⚙ Credenciais do Spotify não encontradas nas variáveis de ambiente.")
        print("Para usar este app, você precisa:")
        print("  1. Criar uma app em: https://developer.spotify.com/dashboard")
        print("  2. Configurar as variáveis de ambiente:")
        print("     SPOTIFY_CLIENT_ID")
        print("     SPOTIFY_CLIENT_SECRET")
        print("\nOu você pode digitar manualmente:")
        
        client_id = input("\nDigite seu Spotify Client ID: ").strip()
        client_secret = input("Digite seu Spotify Client Secret: ").strip()
    
    try:
        if escolha == "1":
            # Baixar playlist
            downloader = SpotifyMusicDownloader(
                client_id=client_id,
                client_secret=client_secret,
                use_oauth=False
            )
            
            # Solicitar ID da playlist
            print("\n" + "="*60)
            print("Para obter o ID da playlist:")
            print("  1. Abra uma playlist no Spotify")
            print("  2. Clique em compartilhar -> Copiar link da playlist")
            print("  3. O ID está no final da URL (ex: /playlist/YOUR_ID_HERE)")
            print("="*60)
            
            playlist_id = input("\nDigite o ID da playlist do Spotify: ").strip()
            
            if not playlist_id:
                print("✗ ID da playlist não pode estar vazio!")
                sys.exit(1)
            
            # Solicitar número máximo de músicas (opcional)
            max_songs_input = input("\nNúmero máximo de músicas a baixar (deixe em branco para todas): ").strip()
            max_songs = int(max_songs_input) if max_songs_input else None
            
            # Iniciar download
            downloader.download_playlist(playlist_id, max_songs)
        
        elif escolha == "2":
            # Baixar músicas curtidas (requer OAuth)
            print("\n" + "="*60)
            print("⚠️  PRIMEIRA VEZ? Configure o Redirect URI:")
            print("  1. Acesse: https://developer.spotify.com/dashboard")
            print("  2. Clique na sua app")
            print("  3. Vá em 'Edit Settings'")
            print("  4. Em 'Redirect URIs', adicione:")
            print("     http://127.0.0.1:8888/callback")
            print("  5. Clique em 'Save'")
            print("="*60)
            
            downloader = SpotifyMusicDownloader(
                client_id=client_id,
                client_secret=client_secret,
                use_oauth=True
            )
            
            # Solicitar número máximo de músicas (opcional)
            max_songs_input = input("\nNúmero máximo de músicas a baixar (deixe em branco para todas): ").strip()
            max_songs = int(max_songs_input) if max_songs_input else None
            
            # Iniciar download
            downloader.download_liked_tracks(max_songs)
        
        else:
            print("✗ Opção inválida!")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\n✗ Programa interrompido pelo usuário.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Erro: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
