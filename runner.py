import os
import threading
from app import app

def start_voice_worker():
    from telegram_voice import start_background
    start_background()

if all(os.getenv(k) for k in ("API_ID", "API_HASH", "SESSION_STRING", "CHANNEL_IDS")):
    threading.Thread(target=start_voice_worker, name="telegram-voice-demo", daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
