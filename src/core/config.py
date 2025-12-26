"""
pydantic-settings — это отдельная библиотека-расширение для Pydantic, предназначенная
для управления конфигурациями и настройками приложения.

    По-сути это просто класс Settings в атрибутах которого хранятся переменные. Но есть встроенные pydantic-settings
    скрытые механики:
        * Встроенная валидация типов
        * Поиск переменных по приоритету:
            1)Аргументы, переданные напрямую в Settings(db_name="admin").
            2)Переменные окружения ОС (Environment Variables).
            3)Файлы настроек (например, .env), указанные в model_config.
            4)Значения по умолчанию, прописанные в самом классе.

        * После того как все поля успешно заполнены и проверены по отдельности, автоматически
        вызываются функции с декоратором @model_validator(mode="after"). Pydantic делает это внутри своего конструктора.

"""
from typing import Literal
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import model_validator


class Settings(BaseSettings):
    """
    Значения присвоенные атрибутам это "4)Значения по умолчанию, прописанные в самом классе."
    При инициализации класса они будут переопределены (при наличии переменных окружения или наличии файла .env)
    """

    # Окружение (dev, test, prod)
    MODE: Literal["dev", "test", "prod"] = "dev"

    # БД параметры
    DB_HOST: str = 'localhost'
    DB_PORT: int = 5432
    DB_USER: str = 'postgres'
    DB_PASSWORD: str
    DB_NAME: str = 'postgres'

    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24

    # API
    API_VERSION: str = "v1"

    # Поле, в которое запишем итоговый URL
    DATABASE_URL: str | None = None

    # Прописываем путь для подгрузки .env при иницилизации класса
    model_config = SettingsConfigDict(env_file=".env")

    @model_validator(mode="after")
    def assemble_db_url(self):
        # Собираем строку подключения после того, как все поля загружены
        self.DATABASE_URL = (
            f"postgresql+asyncpg://"
            f"{self.DB_USER}:{self.DB_PASSWORD}@"
            f"{self.DB_HOST}:{self.DB_PORT}/"
            f"{self.DB_NAME}"
        )
        return self

    @property
    def DEBUG(self) -> bool:
        """Сеттер вместо атрибута "DEBUG:bool = False". Теперь DEBUG=True только в dev режиме"""
        return self.MODE == "dev"


# Глобальный инстанс
settings = Settings()
