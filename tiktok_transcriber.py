import yt_dlp
import whisper
import os
from datetime import datetime

def download_audio(url):
    print("📥 TikTok videó feldolgozása és hang kinyerése...")
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'tiktok_audio.%(ext)s',
        'quiet': True,
        'no_warnings': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return 'tiktok_audio.mp3'

def transcribe_audio(audio_path):
    print("🧠 A Whisper AI most elemzi a szöveget...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, verbose=False)
    return result["text"]

def save_to_txt(text):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"tiktok_leirat_{timestamp}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text.strip())
    print(f"\n✅ Siker! A szöveg elmentve ide: {filename}")

if __name__ == "__main__":
    print("--- TikTok Video-to-Text Converter ---")
    url = input("Másold be a TikTok videó linkjét: ")
    try:
        audio_file = download_audio(url)
        script_text = transcribe_audio(audio_file)
        print("\n--- KINYERT SZÖVEG ---")
        print(script_text)
        save_to_txt(script_text)
        if os.path.exists(audio_file):
            os.remove(audio_file)
    except Exception as e:
        print(f"❌ Hiba történt: {e}")
