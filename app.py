from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "FastAPI is running"}


@app.get("/hello")
def hello(name: str = "world"):
    return {"hello": name}


@app.post("/echo")
def echo(data: dict):
    return {
        "received": data,
        "status": "ok"
    }
