"""
dependencies.py — зависимости для Dependency Injection (DI).

    Тут прописаны все функции-фабрики для Depends(), которые создают объекты,
    необходимые для endpoints.

    Порядок создания (снизу вверх):
    1. get_db() → AsyncSession (подключение к БД)
    2. get_user_repository() → репозиторий
    3. get_user_service() → сервис
    4. endpoint использует сервис → Depends(get_user_service)
"""
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from src.core.database import async_session_maker


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    В AsyncGenerator[AsyncSession, None] параметр None указывает на то, что в генератор нельзя отправить значения.
    Это стандартное соглашение, когда генератор только выдает значения, но не принимает их.
    """
    async with async_session_maker() as session:
        yield session # <--- [ ПАУЗА ]
        # В этот момент управление ушло в Эндпоинт

        # ВЕРНУЛИСЬ СЮДА (Конец запроса)
    # ВЫШЛИ ИЗ WITH -> СЕССИЯ ЗАКРЫЛАСЬ