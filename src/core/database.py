"""
database.py — тут прописано управление подключением к БД и сессиями.

    Здесь создаются:
    - engine: AsyncEngine (подключение к БД, управляет пулом соединений)
    - async_session_maker: sessionmaker (фабрика для создания сессий)
    - Base: DeclarativeBase (базовый класс для ORM-моделей)

    Этот файл импортируется в dependencies.py для создания get_db().
"""
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from src.core.config import settings

# Создаем асинхронный движок подключения к БД
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,  # Логировать SQL запросы в dev режиме
    pool_size=settings.DB_POOL_SIZE,  # Базовое кол-во соединений
    max_overflow=settings.DB_MAX_OVERFLOW,  # Доп. соединения при пиковой нагрузке
    pool_timeout=settings.DB_POOL_TIMEOUT,  # Timeout при ожидании соединения
    pool_recycle=settings.DB_POOL_RECYCLE,  # Пересоздавать старые соединения
    pool_pre_ping=settings.DB_POOL_PRE_PING,  # Проверять соединение перед использованием
)
"""
create_async_engine создает объект AsyncEngine, который:
    - Управляет пулом асинхронных соединений (pool_size, max_overflow)
    - Выполняет SQL-запросы в неблокирующем режиме (async/await)
    - echo=True, выводит все SQL запросы в консоль
    - pool_pre_ping: защита от "мёртвых" соединений (проверка перед использованием)
    - pool_recycle: пересоздание соединений для избежания timeout'ов на БД стороне
"""

# Создаем фабрику асинхронных сессий:
async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
"""
async_sessionmaker создает фабрику для создания AsyncSession объектов:
    - Аргумент engine передает движок, на котором будут создаваться сессии.
    - class_=AsyncSession: указываем, что это асинхронные сессии
    - Опция expire_on_commit=False означает, что после после commit() объекты не станут "истекшими" — их
    атрибуты останутся доступными без дополнительного запроса к базе.
"""


# Объявляем базовый класс для всех ORM-моделей
class Base(DeclarativeBase):
    """
    Все модели (User, Task, etc.) будут наследоваться от этого класса.
    SQLAlchemy будет использовать этот класс для создания таблиц.
    """
    pass
