from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def initialtest():
    return {"status": "ok"}