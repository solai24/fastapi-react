from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.core.config import get_settings
from sqlalchemy.orm import Session
from app.utils.deps import get_db
from app.models.media import Media
from typing import List
from app.schemas.media import MediaOut
from moviepy.editor import AudioFileClip, VideoFileClip
import os
import uuid
import shutil
import time

settings = get_settings()

BASE_DIR = "app/media"
AUDIO_DIR = os.path.join(BASE_DIR, "audio")
VIDEO_DIR = os.path.join(BASE_DIR, "video")
DOC_DIR = os.path.join(BASE_DIR, "document")

AUDIO_EXT = {"mp3", "wav", "m4a", "aac"}
VIDEO_EXT = {"mp4", "mkv", "webm", "avi"}
DOC_EXT   = {"pdf", "doc", "docx", "txt"}
CONTENT_TYPES = ["image/png", "image/jpeg", "video/mp4", "audio/mpeg", "application/pdf"]

for d in [AUDIO_DIR, VIDEO_DIR, DOC_DIR]:
    os.makedirs(d, exist_ok=True)

def save_file(upload_file: UploadFile, folder: str):
    timestamp = int(time.time())
    os.makedirs(os.path.join(folder, str(timestamp)), exist_ok=True)
    file_path = os.path.join(folder, str(timestamp), upload_file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    return file_path

def detect_file_type(filename: str) -> str:
    ext = filename.split(".")[-1].lower()
    if ext in AUDIO_EXT:
        return "audio"
    if ext in VIDEO_EXT:
        return "video"
    if ext in DOC_EXT:
        return "document"
    return "unknown"

def get_media_duration(file_path: str, mime_type: str) -> float | None:
    try:
        if mime_type.startswith("audio"):
            clip = AudioFileClip(file_path)
        elif mime_type.startswith("video"):
            clip = VideoFileClip(file_path)
        else:
            return None

        duration = clip.duration  # seconds (float)
        clip.close()
        return round(duration, 2)
    except Exception:
        return None

router = APIRouter()

@router.post("/upload")
async def upload_media(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),):
    file_type = detect_file_type(file.filename)
    if file.content_type not in CONTENT_TYPES:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    ext = os.path.splitext(file.filename)[1]
    unique_name = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(BASE_DIR, file_type, unique_name)
    print(file_path)
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    file_url = f"{settings.BACKEND_URL}/{file_path}"
    duration = get_media_duration(file_path, file.content_type)
    media = Media(
        filename=unique_name,
        file_type=file_type,
        original_name=file.filename,
        mime_type=file.content_type,
        file_path=file_path,
        file_url=file_url,
        size=os.path.getsize(file_path),
        duration=duration,
    )

    db.add(media)
    db.commit()
    db.refresh(media)

    return {
        "id": media.id,
        "filename": media.filename,
        "original_name": media.original_name,
        "file_type": media.file_type,
        "mime_type": media.mime_type,
        "file_url": media.file_url,
        "size": media.size,
        "duration": media.duration,
    }

@router.get("/audios", response_model=List[MediaOut])
async def list_audios(db: Session = Depends(get_db)):
    return (
        db.query(Media)
        .filter(Media.file_type == "audio")
        .all()
    )

@router.get("/files", response_model=List[MediaOut])
async def list_files(db: Session = Depends(get_db), q: str | None = None):
    query = db.query(Media)
    return (
        query.filter(Media.file_type == q).all()
        if q else
        query.all()
    )

@router.delete("/{media_id}")
def delete_media(media_id: int, db: Session = Depends(get_db)):
    media = db.query(Media).filter(Media.id == media_id).first()
    if not media:
        raise HTTPException(status_code=404, detail="Media not found")

    if os.path.exists(media.file_path):
        try:
            os.remove(media.file_path)
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to delete file: {str(e)}"
            )

    db.delete(media)
    db.commit()
    return {"message": "Deleted successfully"}