from components.chat_service import ChatService
from components.chat_memory import ChatMemory
from components.deepseek_adapter import DeepSeekAdapter

def test_chat_service_flow(monkeypatch):
    # Crear mocks
    memory = ChatMemory()
    adapter = DeepSeekAdapter(api_key="123456", api_url="http://fakeapi.local")

    # Monkeypatch send_message
    def fake_send(messages):
        return "Respuesta simulada"
    monkeypatch.setattr(adapter, "send_message", fake_send)

    chat_service = ChatService(deepseek_adapter=adapter, chat_memory=memory)
    response = chat_service.process_message("Hola")
    assert response == "Respuesta simulada"
    assert len(memory.get_log()) == 3  # system + user + assistant
