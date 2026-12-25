from fastapi import FastAPI
from database import Base, engine
from routers.words import words_router
from fastapi.middleware.cors import CORSMiddleware
from routers.tts import tts_router
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://dansknu.online",
        "https://www.dansknu.online",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(words_router)
app.include_router(tts_router)