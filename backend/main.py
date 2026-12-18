from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypinyin import Style, lazy_pinyin
from snownlp import SnowNLP
from storage import get_history, init_db, save_record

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

init_db()


class AnalyzeRequest(BaseModel):
    text: str


def score_label(score):
    if score >= 0.6:
        return "偏积极"
    elif score <= 0.4:
        return "偏消极"
    else:
        return "中性"


@app.get("/api/profile")
def get_profile():
    return profile


@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    text = req.text
    score = round(SnowNLP(text).sentiments, 2)
    result = {
        "text": text,
        "score": score,
        "label": score_label(score),
        "pinyin": " ".join(lazy_pinyin(text, style=Style.TONE)),
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    save_record(result)
    return result


@app.get("/api/history")
def history():
    return get_history(10)
