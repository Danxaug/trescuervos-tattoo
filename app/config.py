"""
Configuración centralizada de Tres Cuervos Tattoo Studio.
Usa variables de entorno desde el archivo .env
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configuración de la aplicación."""

    # Sanity CMS
    SANITY_PROJECT_ID: str = ""
    SANITY_DATASET: str = "production"
    SANITY_API_TOKEN: str = ""

    # Supabase
    DATABASE_URL: str = ""

    # Seguridad
    SECRET_KEY: str = "cambia-esto-en-produccion-123456789"
    JWT_SECRET: str = "cambia-esto-tambien-123456789"

    # Servicios externos
    RESEND_API_KEY: str = ""
    WOMPI_PUBLIC_KEY: str = ""
    WOMPI_PRIVATE_KEY: str = ""

    # Entorno
    ENVIRONMENT: str = "development"

    @property
    def is_production(self) -> bool:
        """Retorna True si estamos en producción."""
        return self.ENVIRONMENT == "production"

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Retorna una instancia única de Settings (patrón Singleton)."""
    return Settings()


settings = get_settings()
