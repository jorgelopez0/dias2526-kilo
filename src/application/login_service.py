import os
import jwt
from datetime import datetime, timedelta, timezone
from typing import Tuple, Optional
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "default")

class LoginService:
    def __init__(self, especialista_repository):
        """
        Inyectamos el repositorio del especialista. 
        """
        self.especialista_repository = especialista_repository

    def checkCredentials(self, username: str, password_plana: str) -> Tuple[bool, Optional[str]]:
        especialista = self.especialista_repository.getEspecialista(username)
        
        if not especialista:
            return False, "Usuario o contraseña incorrectos"

        valid_credentials = especialista.checkPassword(password_plana)

        if valid_credentials:
            token_jwt = self._generarTokenJWT(especialista)
            return True, token_jwt
        
        else:
            return False, "Usuario o contraseña incorrectos"

    def _generarTokenJWT(self, especialista) -> str:
        payload = {
            "sub": especialista.username,
            "dni": especialista.dni,
            "role": "especialista",
            "exp": datetime.now(timezone.utc) + timedelta(hours=8)
        }
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")