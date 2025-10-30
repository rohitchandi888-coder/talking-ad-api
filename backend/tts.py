from gtts import gTTS

def text_to_speech(text):
    os.makedirs("audio", exist_ok=True)
    path = "audio/output.mp3"
    tts = gTTS(text=text, lang='en')
    tts.save(path)
    return path
