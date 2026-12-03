from fastapi import FastAPI

app = FastAPI(title="Winter Backend Lab")

@app.get("/")
def root():
    return {"status": "running", "day": 1}

@app.get("/square/{num}")
def square(num: int):
    return {"input": num, "square": num * num}