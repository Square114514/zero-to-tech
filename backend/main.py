from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypinyin import Style, lazy_pinyin
from snownlp import SnowNLP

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


def score_label(score):
    if score >= 0.6:
        return "cum shot"
    elif score <= 0.4:
        return "完蛋噜"
    else:
        return "nbcs"


@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    text = req.text
    score = round(SnowNLP(text).sentiments, 2)
    return {
        "text": req.text,
        "score": score,
        "label": score_label(score),
        "pinyin": " ".join(lazy_pinyin(text, style=Style.TONE)),
    }
