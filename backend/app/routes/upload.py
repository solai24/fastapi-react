from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil
import time

BASE_DIR = "./app/uploads"
AUDIO_DIR = os.path.join(BASE_DIR, "audio")
VIDEO_DIR = os.path.join(BASE_DIR, "video")
DOC_DIR = os.path.join(BASE_DIR, "documents")

for d in [AUDIO_DIR, VIDEO_DIR, DOC_DIR]:
    os.makedirs(d, exist_ok=True)


def save_file(upload_file: UploadFile, folder: str):
    timestamp = int(time.time())
    os.makedirs(os.path.join(folder, str(timestamp)), exist_ok=True)
    file_path = os.path.join(folder, str(timestamp), upload_file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    return file_path

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    filename = file.filename.lower()

    if filename.endswith((".mp3", ".wav")):
        path = save_file(file, AUDIO_DIR)

    elif filename.endswith((".mp4", ".mkv")):
        path = save_file(file, VIDEO_DIR)

    elif filename.endswith((".pdf", ".doc", ".docx")):
        path = save_file(file, DOC_DIR)

    else:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "path": path
    }