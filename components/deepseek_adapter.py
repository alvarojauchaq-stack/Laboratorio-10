import requests
from fastapi import HTTPException

class DeepSeekAdapter:
    """
    Componente intermediario que realiza las solicitudes HTTP hacia la API de DeepSeek.
    """

    def __init__(self, api_key: str, api_url: str):
        self.api_key = api_key
        self.api_url = api_url

    def send_message(self, messages: list):
        try:
            response = requests.post(
                self.api_url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "deepseek-chat",
                    "messages": messages,
                    "temperature": 0.8,
                    "max_tokens": 512,
                },
                timeout=60,
            )
        except requests.exceptions.RequestException as e:
            raise HTTPException(status_code=500, detail=f"Error al conectar con DeepSeek: {e}")

        if response.status_code != 200:
            raise HTTPException(status_code=response.status_code, detail=response.text)

        data = response.json()
        return data.get("choices", [{}])[0].get("message", {}).get("content", "")
