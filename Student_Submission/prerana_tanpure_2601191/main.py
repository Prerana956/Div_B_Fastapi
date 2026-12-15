from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Prerana! Welcome to FastAPI"}
@app.post("/")
def demo(a:int,b:int):
    return{
        "ressult":a+b
    }