from fastapi import FastAPI
from app.schemas.schemas import URLRequest
from app.utils.generator import generate_short_code
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "SnapLink API is running!"}

@app.post("/shorten")
def shorten_url(data: URLRequest):
    short_code = generate_short_code()
    return {
        "original_url": data.url,
        "short_code": short_code
    }