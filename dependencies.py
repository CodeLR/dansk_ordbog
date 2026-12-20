from sqlalchemy.orm import Session
from database import SessionFactory

def get_db():
    db=SessionFactory()
    try:
        yield db
    finally:
        db.close()


def first_word_in_words(word:str):
    return word[0].upper()
