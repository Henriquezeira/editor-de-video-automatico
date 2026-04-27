from fastapi import APIRouter
from pydantic import BaseModel
import subprocess
import json
import os
import shutil
import threading
import http.server
import socketserver
from pathlib import Path

router = APIRouter()

class RenderRequest(BaseModel):
    job_id: str
    scenes: list[dict]
    subtitles: list[dict]
    fps: int
    duration_frames: int

# Servidor HTTP simples para servir vídeos ao Remotion
_server = None

def start_video_server():
    global _server
    if _server is not None:
        return
    handler = http.server.SimpleHTTPRequestHandler
    handler.directory = "/tmp/video-ai"  # type: ignore
    
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory="/tmp/video-ai", **kwargs)
        def log_message(self, format, *args):
            pass  # silencia logs

    socketserver.TCPServer.allow_reuse_address = True
    _server = socketserver.TCPServer(("", 9000), QuietHandler)
    thread = threading.Thread(target=_server.serve_forever, daemon=True)
    thread.start()

# Inicia servidor ao importar
start_video_server()

@router.post("/render")
async def render_video(req: RenderRequest):
    job_dir = f"/tmp/video-ai/{req.job_id}"
    output_path = f"{job_dir}/final.mp4"
    props_path = f"{job_dir}/props.json"

    remotion_dir = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../../remotion")
    )

    # Vídeo servido via HTTP na porta 9000
    props = {
        "videoSrc": f"http://localhost:9000/{req.job_id}/cut.mp4",
        "scenes": req.scenes,
        "subtitles": req.subtitles,
        "fps": req.fps,
    }

    with open(props_path, "w") as f:
        json.dump(props, f, ensure_ascii=False)

    cmd = [
    "npx", "remotion", "render",
    "MainVideo",
    output_path,
    f"--props={props_path}",
    "--frames", f"0-{req.duration_frames - 1}",
    "--codec=h264",
    "--concurrency=8",
    "--crf=23",
    "--scale=0.5",
]

    result = subprocess.run(
        cmd, cwd=remotion_dir,
        capture_output=True, text=True, timeout=600
    )

    if result.returncode != 0:
        return {
            "status": "error",
            "message": result.stderr[-3000:]
        }

    return {
        "status": "ok",
        "output_path": output_path
    }