from fastapi import HTTPException, status

class AuthManager:
    """
    Componente encargado de validar la clave API que el frontend envía en las solicitudes.
    """

    def __init__(self, accepted_api_key: str):
        self.accepted_api_key = accepted_api_key

    def validate(self, provided_key: str):
        if provided_key != self.accepted_api_key:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="API Key inválida o faltante",
            )
        return True


