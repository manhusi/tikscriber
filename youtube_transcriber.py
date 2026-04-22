import yt_dlp
import whisper
import os
from datetime import datetime

def download_audio(url):
    print("📥 YouTube videó letöltése (speciális kliens emulációval)...")
    ydl_opts = {
        'format': 'm4a/bestaudio/best',
        'outtmpl': 'yt_audio.%(ext)s',
        'quiet': True,
        'no_warnings': True,
        # EZ A ÚJ TRÜKK: Különböző klienseket próbálunk meg, hogy kijátsszuk a tiltást
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
                'skip': ['hls', 'dash']
            }
        },
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return 'yt_audio.mp3'

def transcribe_audio(audio_path):
    print("🧠 Az AI (Whisper) most generálja a leiratot...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, verbose=False)
    return result["text"]

def save_to_txt(text):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"youtube_leirat_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text.strip())
    print(f"\n✅ Kész! Mentve: {filename}")

if __name__ == "__main__":
    print("--- YouTube Video-to-Text (Fix 403) ---")
    url = input("Másold be a YouTube videó linkjét: ")
    try:
        audio_file = download_audio(url)
        script_text = transcribe_audio(audio_file)
        print("\n" + "="*30 + "\n" + script_text + "\n" + "="*30)
        save_to_txt(script_text)
        if os.path.exists(audio_file):
            os.remove(audio_file)
    except Exception as e:
        print(f"❌ Hiba: {e}")
