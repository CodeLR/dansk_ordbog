import asyncio
from translator import translate_word,get_danish_article,TranslationError
from model import Words
from dependencies import first_word_in_words
import datetime
from fastapi import HTTPException



async def add_words_func(word:str):
    clean_word=word.strip().lower()

    if not clean_word:
        raise HTTPException(
            status_code=400,
            detail="Word cannot be empty"
    )

    try:
        translation, article = await asyncio.gather(
            translate_word(clean_word),
            get_danish_article(clean_word)
        )
    except TranslationError as e:
        raise HTTPException(status_code=503, detail=str(e))
    if not translation or translation.strip().lower() == clean_word:
        raise HTTPException(
            status_code=404,
            detail=f"Слово '{clean_word}' не найдено или не переводится"
        )
    else:
        new_word=Words(
                article=article,
                words=clean_word,
                first_letter=first_word_in_words(clean_word),
                translation_ru=translation.strip().lower()
                )
        return new_word


    
         
    

