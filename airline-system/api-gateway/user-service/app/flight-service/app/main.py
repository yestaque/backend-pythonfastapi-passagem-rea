from fastapi import FastAPI

from database import Base
from database import engine

from routes import router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "Flight Service funcionando"
    }