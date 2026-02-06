from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.deps import get_db
from app.models.media import Media
import os
import uuid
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

# @router.post("/upload")
# async def upload_file(file: UploadFile = File(...)):
#     filename = file.filename.lower()

#     if filename.endswith((".mp3", ".wav")):
#         path = save_file(file, AUDIO_DIR)

#     elif filename.endswith((".mp4", ".mkv")):
#         path = save_file(file, VIDEO_DIR)

#     elif filename.endswith((".pdf", ".doc", ".docx")):
#         path = save_file(file, DOC_DIR)

#     else:
#         raise HTTPException(status_code=400, detail="Unsupported file type")

#     return {
#         "filename": file.filename,
#         "content_type": file.content_type,
#         "path": path
#     }

@router.post("/upload")
async def upload_media(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),):
    # validate file
    if file.content_type not in ["image/png", "image/jpeg", "video/mp4", "audio/mpeg", "application/pdf"]:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    # unique filename
    ext = os.path.splitext(file.filename)[1]
    unique_name = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(BASE_DIR, unique_name)

    # save file to disk
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # save metadata to DB
    media = Media(
        filename=unique_name,
        original_name=file.filename,
        mime_type=file.content_type,
        file_path=file_path,
        size=os.path.getsize(file_path),
    )

    db.add(media)
    db.commit()
    db.refresh(media)

    return {
        "id": media.id,
        "filename": media.filename,
        "original_name": media.original_name,
        "mime_type": media.mime_type,
        "size": media.size,
    }
