from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from routes import transcribe, scenes, render, images
import os

app = FastAPI(title="Video AI Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve os vídeos como arquivos estáticos
os.makedirs("/tmp/video-ai", exist_ok=True)
app.mount("/videos", StaticFiles(directory="/tmp/video-ai"), name="videos")

app.include_router(transcribe.router, prefix="/api")
app.include_router(scenes.router, prefix="/api")
app.include_router(render.router, prefix="/api")
app.include_router(images.router, prefix="/api")