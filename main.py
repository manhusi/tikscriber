import yt_dlp
import whisper
import os
from datetime import datetime

def download_audio(url):
    print("📥 Hang kinyerése a Reel videóból...")
    ydl_opts = {
        'format': 'm4a/bestaudio/best',
        'outtmpl': 'temp_audio.%(ext)s',
        'quiet': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return 'temp_audio.mp3'

def transcribe_audio(audio_path):
    print("🧠 Az AI (Whisper) most hallgatja a narrációt...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, verbose=False)
    return result["text"]

def save_to_txt(text):
    # Időbélyeg generálása (pl: 20260412_143005)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reel_leirat_{timestamp}.txt"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text.strip())
    print(f"\n✅ Kész! A leirat mentve: {filename}")

if __name__ == "__main__":
    url = input("Másold be az Instagram Reel linkjét: ")
    try:
        audio_file = download_audio(url)
        script_text = transcribe_audio(audio_file)
        
        print("-" * 30)
        print(script_text)
        print("-" * 30)
        
        save_to_txt(script_text)
        
        if os.path.exists(audio_file):
            os.remove(audio_file)
            
    except Exception as e:
        print(f"❌ Hiba: {e}")