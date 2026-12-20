from sqlalchemy import text
from database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("PostgreSQL работает:", result.scalar())

except Exception as error:
    print("Ошибка подключения:", error)