from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST"],
)

profile = {
    "heroTitle": "Floptropica💅",
    "heroSubtitle": "smack my ass like a drum",
    "featuredWork": {
        "kicker": "Song",
        "title": "橘子酸",
        "copy": "感情像橘瓣，吃到嘴巴酸",
        "linkLabel": "吸入",
    },
    "identity": {
        "motto": "唱歌跳舞我们一起到天亮",
        "learning": "醉在这一地野花香",
    },
}


class AnalyzeRequest(BaseModel):
    text: str


@app.get("/api/profile")
def get_profile():
    return profile


@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    return {
        "text": req.text,
        "score": 0.13,
        "label": "nbcs",
        "pinyin": "tbc...",
    }
