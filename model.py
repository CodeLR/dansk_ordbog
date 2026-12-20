from sqlalchemy.orm import mapped_column,Mapped
from database import Base
from sqlalchemy import String,Integer,DateTime,func



class Words(Base):
    __tablename__ = "Words"
    id:Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    article: Mapped[str | None] = mapped_column(String(5), nullable=True)
    words:Mapped[str] = mapped_column(String(50),nullable=False,unique=True)
    first_letter:Mapped[str] = mapped_column(String(1),nullable=False,index=True)
    translation_ru:Mapped[str] = mapped_column(String(100),nullable=False,default="")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    


