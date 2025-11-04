from components.chat_memory import ChatMemory

def test_add_and_clear_memory():
    memory = ChatMemory()
    memory.add_message("user", "Hola")
    # Inicialmente hay 1 mensaje system + 1 user
    assert len(memory.get_log()) == 2
    memory.reset()
    # Después del reset solo queda system
    assert len(memory.get_log()) == 1
