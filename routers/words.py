from fastapi import APIRouter,Depends,HTTPException
from dependencies import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from crud import add_words_func
from schemes import ResponseWords
from model import Words
words_router = APIRouter(prefix="/words", tags=["Words"])


@words_router.post('/',response_model=ResponseWords)
async def add_words(word:str,db:Session=Depends(get_db)):
    new_word=await add_words_func(word)
    print(new_word)
    db.add(new_word)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400,detail="This word is already in the dictionary.")
    db.refresh(new_word)
    return new_word


@words_router.get('/')
def get_all_words(db:Session=Depends(get_db)):
    words_list=db.scalars(select(Words)).all()
    return  words_list