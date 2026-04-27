from fastapi import APIRouter, UploadFile, File
import uuid
import shutil
import os
from services.whisper_service import transcribe_video
from services.ffmpeg_service import detect_silence, cut_silence, get_fps

router = APIRouter()

UPLOAD_DIR = "/tmp/video-ai"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    job_id = str(uuid.uuid4())
    job_dir = f"{UPLOAD_DIR}/{job_id}"
    os.makedirs(job_dir)
    
    # Salva vídeo original
    original_path = f"{job_dir}/original.mp4"
    with open(original_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    # Detecta silêncios
    silences = detect_silence(original_path)
    
    # Corta silêncios
    cut_path = f"{job_dir}/cut.mp4"
    cut_silence(original_path, cut_path, silences)
    
    # Transcreve o vídeo JÁ CORTADO
    subtitles = transcribe_video(cut_path)
    fps = get_fps(cut_path)
    
    # Calcula duração total em frames
    if subtitles:
        duration_seconds = subtitles[-1]["end"]
        duration_frames = round(duration_seconds * fps)
    else:
        duration_frames = 0
    
    return {
    "job_id": job_id,
    "subtitles": subtitles,
    "fps": fps,
    "duration_frames": duration_frames,
    "cut_video_path": cut_path,
    "original_video_path": original_path,
    "video_url": f"http://localhost:8000/videos/{job_id}/cut.mp4"
}