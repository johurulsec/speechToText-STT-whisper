
import whisper

def speech_to_text(audio_path):
    print("Loading model...")
    model = whisper.load_model("base")

    print("Transcribing audio...")
    result = model.transcribe(audio_path)

    text = result["text"]
    return text
