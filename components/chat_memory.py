class ChatMemory:
    """
    Componente responsable de almacenar y limpiar el historial del chat.
    """

    def __init__(self):
        self.reset()

    def add_message(self, role: str, content: str):
        self.chat_log.append({"role": role, "content": content})

    def get_log(self):
        return self.chat_log

    def reset(self):
        self.chat_log = [
            {"role": "system", "content": "Eres un asistente útil y amable."}
        ]
