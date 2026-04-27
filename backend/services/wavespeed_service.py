import httpx
import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

WAVESPEED_API_KEY = os.environ.get("WAVESPEED_API_KEY")

async def generate_image(prompt: str, scene_id: str, job_id: str) -> str:
    enhanced_prompt = f"Ilustração estilo flat design, clean, minimalista: {prompt}. Sem texto, sem palavras."
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        # Envia requisição
        response = await client.post(
            "https://api.wavespeed.ai/api/v2/wavespeed-ai/flux-dev",
            headers={
                "Authorization": f"Bearer {WAVESPEED_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "prompt": enhanced_prompt,
                "size": "9:16",
                "num_inference_steps": 28,
                "guidance_scale": 3.5
            }
        )
        
        data = response.json()
        prediction_id = data["data"]["id"]
        
        # Polling até terminar
        for _ in range(60):
            result = await client.get(
                f"https://api.wavespeed.ai/api/v2/predictions/{prediction_id}",
                headers={"Authorization": f"Bearer {WAVESPEED_API_KEY}"}
            )
            result_data = result.json()
            status = result_data["data"]["status"]
            
            if status == "succeeded":
                image_url = result_data["data"]["outputs"][0]
                
                # Baixa e salva localmente
                img_response = await client.get(image_url)
                save_dir = f"/tmp/video-ai/{job_id}"
                Path(save_dir).mkdir(parents=True, exist_ok=True)
                save_path = f"{save_dir}/img_{scene_id}.jpg"
                Path(save_path).write_bytes(img_response.content)
                
                return save_path
            
            if status == "failed":
                raise Exception(f"WaveSpeed falhou: {result_data}")
            
            await asyncio.sleep(2)
    
    raise Exception("Timeout gerando imagem")