from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from engine import ImageGenerator
import uuid
import os

app = FastAPI(title="Text-to-Image API", description="A professional API for generating images from text.")

# Initialize generator globally for reuse
generator = None

class GenerationRequest(BaseModel):
    prompt: str
    negative_prompt: Optional[str] = None
    steps: Optional[int] = 30
    scale: Optional[float] = 7.5

@app.on_event("startup")
async def startup_event():
    global generator
    generator = ImageGenerator()

@app.post("/generate")
async def generate_image(request: GenerationRequest):
    if not generator:
        raise HTTPException(status_code=503, detail="Model not initialized")
    
    try:
        image = generator.generate(
            prompt=request.prompt,
            negative_prompt=request.negative_prompt,
            num_inference_steps=request.steps,
            guidance_scale=request.scale
        )
        
        if image:
            filename = f"{uuid.uuid4()}.png"
            path = generator.save_image(image, filename)
            return {"status": "success", "filename": filename, "path": path}
        else:
            raise HTTPException(status_code=500, detail="Generation failed")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "device": generator.device if generator else "unknown"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
