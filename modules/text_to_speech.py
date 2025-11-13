from gtts import gTTS
import os
import uuid

def text_to_speech(text):
    tts = gTTS(text)
    filename = f"static/uploads/tts_{uuid.uuid4()}.mp3"
    tts.save(filename)
    return filename
