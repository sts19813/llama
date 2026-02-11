import sounddevice as sd
import scipy.io.wavfile as wav

RATE = 16000
DURATION = 5  # segundos

print("Grabando... habla en inglés")
audio = sd.rec(int(DURATION * RATE), samplerate=RATE, channels=1)
sd.wait()

wav.write("test.wav", RATE, audio)
print("Grabación guardada como test.wav")
