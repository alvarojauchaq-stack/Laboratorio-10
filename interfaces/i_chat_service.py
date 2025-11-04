from abc import ABC, abstractmethod

class IChatService(ABC):
    @abstractmethod
    def send_message(self, user_id: str, message: str) -> str:
        """Envía un mensaje al modelo de lenguaje y retorna la respuesta."""
        pass

    @abstractmethod
    def get_history(self, user_id: str) -> list:
        """Obtiene el historial de conversación del usuario."""
        pass


