from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class BrandRequest(BaseModel):
    idea: str

@app.get("/")
def home():
    return {"message": "BRANDAI Backend Running"}

@app.post("/generate-brand")
def generate_brand(data: BrandRequest):
    idea = data.idea

    return {
        "brand_name": f"{idea}AI",
        "tagline": f"Innovating {idea} with AI",
        "description": f"{idea} brand powered by Generative AI automation."
    }
