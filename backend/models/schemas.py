from pydantic import BaseModel
from typing import Literal, Optional, List

LayoutType = Literal["A", "B", "C+", "D", "E", "F", "G", "H", "I", "BONECO"]

class Subtitle(BaseModel):
    index: int
    start: float
    end: float
    text: str
    sentiment: Literal["positive", "negative", "neutral"] = "neutral"

class Scene(BaseModel):
    id: str = ""
    layout: LayoutType
    start_subtitle_index: int
    text: str
    subtext: Optional[str] = None
    icon: Optional[str] = None
    color: Optional[str] = None
    image_url: Optional[str] = None
    start_frame: int = 0
    end_frame: int = 0
    duration_frames: int = 0
    start_time: float = 0.0
    end_time: float = 0.0

class VideoProject(BaseModel):
    job_id: str
    original_video_path: str
    cut_video_path: str
    subtitles: List[Subtitle]
    scenes: List[Scene]
    fps: int = 30
    duration_frames: int