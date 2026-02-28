import os

print("=== SOUND TEST STARTED ===")

if os.path.exists("deterrent.wav"):

    print("Playing deterrent.wav")

    os.system("aplay deterrent.wav")

else:

    print("ERROR: deterrent.wav file not found")

print("=== SOUND TEST COMPLETE ===")