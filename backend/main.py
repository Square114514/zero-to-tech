from fastapi import FastAPI

app = FastAPI()

profile = {
    "heroTitle": "floptropica",
    "heroSubtitle": "smack my ass like a drum",
}


@app.get("/api/profile")
def get_profile():
    return profile
