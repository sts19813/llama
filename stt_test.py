from faster_whisper import WhisperModel

# forzar CPU
model = WhisperModel("base.en", device="cuda", compute_type="float16")

segments, info = model.transcribe("test.wav")

print("Detected language:", info.language)
print("Transcription:")

for seg in segments:
    print(seg.text)
