from fastapi import FastAPI
from database import Base,engine
from routers.words import words_router
from sqlalchemy import inspect
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # позже можно заменить на точный домен вашего сайта на Vercel
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


Base.metadata.create_all(bind=engine)

#inspector=inspect(engine)

app.include_router(words_router)





