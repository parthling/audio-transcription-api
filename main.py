from fastapi import FastAPI, File, UploadFile
from dotenv import load_dotenv
from os import getenv
from openai import OpenAI

load_dotenv()

client = OpenAI()
app = FastAPI()


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Audio transcription API is running"}

@app.post("/v1/transcriptions")
def transcribe(file: UploadFile = File(...)):
    transcript = client.audio.transcriptions.create(model="whisper-1", file=(file.filename, file.file))
    return {"filename": file.filename, "transcript": transcript.text}