from fastapi import APIRouter
from pydantic import BaseModel
from services.claude_service import plan_scenes, analyze_sentiment, refine_scene
from services.sync_service import sync_scenes_to_frames

router = APIRouter()

class PlanRequest(BaseModel):
    job_id: str
    subtitles: list[dict]
    fps: int

class RefineRequest(BaseModel):
    job_id: str
    scene: dict
    instruction: str
    subtitles: list[dict]

@router.post("/plan-scenes")
async def plan_scenes_route(req: PlanRequest):
    # 1. Analisa sentimento das legendas
    subtitles_with_sentiment = analyze_sentiment(req.subtitles)
    
    # 2. Claude planeja as cenas (retorna índices)
    raw_scenes = plan_scenes(subtitles_with_sentiment)
    
    # 3. Código sincroniza índices com frames exatos
    synced_scenes = sync_scenes_to_frames(raw_scenes, subtitles_with_sentiment, req.fps)
    
    return {
        "subtitles": subtitles_with_sentiment,
        "scenes": synced_scenes
    }

@router.post("/refine-scene")
async def refine_scene_route(req: RefineRequest):
    refined = refine_scene(req.scene, req.instruction, req.subtitles)
    synced = sync_scenes_to_frames([refined], req.subtitles, 30)
    return {"scene": synced[0]}