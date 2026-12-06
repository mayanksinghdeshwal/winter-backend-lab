from fastapi import FastAPI
from database import engine, Base
from routers import trips

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Winter Backend Lab")
app.include_router(trips.router)

@app.get("/")
def health_check():
    return {"status": "online", "database": "connected"}