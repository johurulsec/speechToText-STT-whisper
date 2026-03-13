
from transcribe import speech_to_text

audio_file = "audio/sample_bangla_vits.mp3"

text = speech_to_text(audio_file)

print("\n----- TRANSCRIPTION -----")
print(text)
