from fastapi import FastAPI

app = FastAPI(title="ResearchPilot AI")


@app.get("/")
def home():
    return {"message": "ResearchPilot AI"}


@app.get("/health")
def health():
    return {"status": "ok"}
