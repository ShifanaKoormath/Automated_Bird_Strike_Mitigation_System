import winsound
import threading
import os

SOUND_FILE = "deterrent.wav"

def play_sound():
    try:
        if os.path.exists(SOUND_FILE):
            winsound.PlaySound(SOUND_FILE, winsound.SND_FILENAME)
        else:
            winsound.Beep(2000, 500)  # fallback beep
    except:
        pass

def deterrent_on():
    print("[ALERT] Deterrent Activated")
    threading.Thread(target=play_sound, daemon=True).start()

def deterrent_off():
    print("[INFO] Deterrent OFF")