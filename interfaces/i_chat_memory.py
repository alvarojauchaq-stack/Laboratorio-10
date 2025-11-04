from abc import ABC, abstractmethod

class IChatMemory(ABC):
    @abstractmethod
    def add_message(self, user_id: str, message: str, role: str):
        """Guarda un mensaje del usuario o del asistente en la memoria."""
        pass

    @abstractmethod
    def get_conversation(self, user_id: str) -> list:
        """Devuelve el historial de conversación del usuario."""
        pass

    @abstractmethod
    def clear_conversation(self, user_id: str):
        """Limpia la memoria de conversación de un usuario."""
        pass


