from components.chat_memory import ChatMemory
from components.deepseek_adapter import DeepSeekAdapter

class ChatService:
    """
    Componente central que coordina la lógica de conversación entre usuario, memoria y DeepSeek.
    """

    def __init__(self, deepseek_adapter: DeepSeekAdapter, chat_memory: ChatMemory):
        self.deepseek = deepseek_adapter
        self.memory = chat_memory

    def process_message(self, user_message: str):
        # Agregar mensaje del usuario
        self.memory.add_message("user", user_message)

        # Obtener respuesta del modelo
        bot_message = self.deepseek.send_message(self.memory.get_log())

        # Agregar respuesta del bot al historial
        self.memory.add_message("assistant", bot_message)

        return bot_message

    def clear_chat(self):
        self.memory.reset()
        return {"message": "🧹 Historial del chat limpiado correctamente."}
