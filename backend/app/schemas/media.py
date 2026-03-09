from pydantic import BaseModel

class MediaOut(BaseModel):
    id: int
    original_name: str
    filename: str
    file_type: str
    file_path: str
    file_url: str
    mime_type: str
    size: int | None
    duration: float | None

    class Config:
        from_attributes = True
