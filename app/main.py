from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"ok": True}

@app.get("/hello")
def hello():
    return {"message": "Hello from Azure!"}
