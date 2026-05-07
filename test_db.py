from sqlalchemy import text
from app.database import engine

async def test_connection():
    try:
        # Пытаемся подключиться и выполнить простой запрос
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT 5"))
            print("✅ Подключение успешно!")
            print(f"Результат: {result.fetchone()}")
            return True
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
        return False

# Запуск
import asyncio
asyncio.run(test_connection())
