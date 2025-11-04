# main.py
import os
import uvicorn
from fastapi import FastAPI, Security
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import APIKeyHeader, APIKeyQuery
from dotenv import load_dotenv
from pydantic import BaseModel

# Importar componentes
from components.auth_manager import AuthManager
from components.chat_service import ChatService
from components.chat_memory import ChatMemory
from components.deepseek_adapter import DeepSeekAdapter
from components.weather_adapter import WeatherAdapter


# Cargar variables del entorno
load_dotenv()
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"
ACCEPTED_API_KEY = os.getenv("ACCEPTED_API_KEY", "123456")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")



# Inicializar componentes
auth_manager = AuthManager(ACCEPTED_API_KEY)
chat_memory = ChatMemory()
deepseek_adapter = DeepSeekAdapter(DEEPSEEK_API_KEY, DEEPSEEK_API_URL)
chat_service = ChatService(deepseek_adapter, chat_memory)
weather_adapter = WeatherAdapter(WEATHER_API_KEY)

# FastAPI app
app = FastAPI(title="Chatbot con DeepSeek", version="2.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Seguridad
api_key_query = APIKeyQuery(name="api-key", auto_error=False)
api_key_header = APIKeyHeader(name="x-api-key", auto_error=False)

def get_api_key(
    api_key_query: str = Security(api_key_query),
    api_key_header: str = Security(api_key_header),
):
    return api_key_query or api_key_header

# Modelo entrada
class UserInputIn(BaseModel):
    prompt: str

@app.get("/")
async def root():
    return {"message": "✅ Servidor FastAPI con arquitectura basada en componentes."}

@app.post("/")
async def chat(user_input: UserInputIn, api_key: str = Security(get_api_key)):
    auth_manager.validate(api_key)
    response = chat_service.process_message(user_input.prompt)
    return {"response": response}

@app.delete("/")
async def clear(api_key: str = Security(get_api_key)):
    auth_manager.validate(api_key)
    return chat_service.clear_chat()

@app.get("/weather/{city}")
async def get_weather(city: str, api_key: str = Security(get_api_key)):
    auth_manager.validate(api_key)
    clima = weather_adapter.get_weather(city)
    return {"clima": clima}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)




