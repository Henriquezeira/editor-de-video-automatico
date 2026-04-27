from fastapi import APIRouter
from pydantic import BaseModel
from services.wavespeed_service import generate_image

router = APIRouter()

class ImageRequest(BaseModel):
    job_id: str
    scene_id: str
    prompt: str

@router.post("/generate-image")
async def generate_image_route(req: ImageRequest):
    try:
        image_path = await generate_image(
            prompt=req.prompt,
            scene_id=req.scene_id,
            job_id=req.job_id
        )
        return {
            "status": "ok",
            "image_path": image_path
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }