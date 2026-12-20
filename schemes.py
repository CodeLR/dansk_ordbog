from pydantic import BaseModel,ConfigDict
import datetime


class ResponseWords(BaseModel):
    id:int
    article: str | None = None
    words:str
    first_letter:str
    translation_ru:str
    created_at: datetime.datetime

    model_config = ConfigDict(from_attributes=True)
    

    