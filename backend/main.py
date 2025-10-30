from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse
import os
from tts import text_to_speech

app = FastAPI()

@app.post("/generate")
async def generate_video(image: UploadFile, script: str = Form(...)):
    image_path = f"uploads/{image.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(image_path, "wb") as f:
        f.write(await image.read())
    audio_path = text_to_speech(script)
    # Simulate Wav2Lip process
    os.system(f"cp {image_path} output.mp4")  # Placeholder for lipsync video
    return FileResponse("output.mp4", media_type="video/mp4")
