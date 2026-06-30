from fastapi import FastAPI, File, UploadFile, Request
from dotenv import load_dotenv
from os import getenv
from openai import AsyncOpenAI
from fastapi.responses import HTMLResponse

load_dotenv()

client = AsyncOpenAI()
app = FastAPI()

@app.get("/")
async def read_root():
    return show_form()

@app.get("/form")
def show_form():
    return build_response(None)
    
@app.post("/transcription")
async def transcribe(request:Request,audio_file: UploadFile = File(...)):
    #oversized files
    if (audio_file.size > (1024*1024)):
        #question: does this have an error stream or smn
        return "File size greater than 25MB."
    
    #unsupoorted formats
    allowed_extensions = {"mp3","mp4","mpeg","mpga","m4a","wav","webm","flac","ogg"}
    extension = audio_file.filename.split(".")
    if extension[len(extension)-1] not in allowed_extensions:
        return "Invalid file type."
    
    #upstream api failures
    transcript = await client.audio.transcriptions.create(model="whisper-1", file=(audio_file.filename, audio_file.file))
    upload_message = "Filename: " + audio_file.filename + " Transcript: " + transcript.text
    return build_response(upload_message)

def build_response(upload_message: str):
    message = upload_message if upload_message is not None else ""
    html = f"""<html>
                <head>
                    <title>Audio File Uploader</title>
                </head>
                <body>
                    <h1>{message}</h1>
                    <h1>Audio File Uploader</h1>
                    <form action="/transcription" method="post" enctype="multipart/form-data">
                    <label>Select Audio File</label><br>
                    <input type="file" name="audio_file"><br><br>
                    <input type="submit" value="Upload">
                    </form>
                </body>
            </html>"""
    return HTMLResponse(
        content=html
    )



    