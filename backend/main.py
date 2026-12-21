import os
import uuid
from datetime import datetime, timezone

from dotenv import load_dotenv
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypinyin import Style, lazy_pinyin
from snownlp import SnowNLP
from storage import get_history, init_db, save_record

load_dotenv()  # ← 读同目录下的 .env

ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS").split(",")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_credentials=True,
)

profile = {
    "heroTitle": "Floptropica💅",
    "heroSubtitle": "Cupcakke, Jiafei, ...",
    "featuredWork": {
        "kicker": "Song",
        "title": "橘子酸",
        "copy": "感情像吃橘瓣，吃到嘴巴酸",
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


def get_session_id(request: Request, response: Response) -> str:
    sid = request.cookies.get("session_id")
    if not sid:
        sid = uuid.uuid4().hex
        response.set_cookie(
            "session_id",
            sid,
            httponly=True,
            samesite="lax",
            max_age=60 * 60 * 24 * 30,
        )
    return sid


def score_label(score):
    if score >= 0.6:
        return "cumshot"
    elif score <= 0.4:
        return "nbcs"
    else:
        return "done"


@app.get("/api/profile")
def get_profile():
    return profile


@app.post("/api/analyze")
def analyze(req: AnalyzeRequest, request: Request, response: Response):
    sid = get_session_id(request, response)
    text = req.text
    score = round(SnowNLP(text).sentiments, 2)
    result = {
        "text": text,
        "score": score,
        "label": score_label(score),
        "pinyin": " ".join(lazy_pinyin(text, style=Style.TONE)),
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    save_record(sid, result)
    return result


@app.get("/api/history")
def history(request: Request, response: Response, limit: int = 10):
    sid = get_session_id(request, response)
    return get_history(sid, limit)
