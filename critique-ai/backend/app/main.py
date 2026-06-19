from fastapi import FastAPI

app = FastAPI(title="Interview Critique Tool API")

@app.get("/")
def read_root():
    return {"status": "Adversarial Engine Online"}