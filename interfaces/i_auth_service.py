from abc import ABC, abstractmethod

class IAuthService(ABC):
    @abstractmethod
    def verify_token(self, token: str) -> bool:
        """Verifica si el token de autenticación es válido."""
        pass

    @abstractmethod
    def get_user_info(self, token: str) -> dict:
        """Obtiene la información del usuario autenticado."""
        pass


