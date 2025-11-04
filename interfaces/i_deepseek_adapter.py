from abc import ABC, abstractmethod

class IDeepSeekAdapter(ABC):
    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """Genera una respuesta a partir del mensaje del usuario usando la API DeepSeek."""
        pass

    @abstractmethod
    def check_connection(self) -> bool:
        """Verifica la conexión con la API externa."""
        pass



