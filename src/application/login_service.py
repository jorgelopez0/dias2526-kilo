import jwt
from datetime import datetime, timedelta, timezone
from typing import Tuple, Optional
from flask import current_app


class LoginService:
    def __init__(self, especialista_repository):
        """
        Inyectamos el repositorio del especialista.
        """
        self.especialista_repository = especialista_repository

    def check_credentials(self, username: str, password_plana: str) -> Tuple[bool, Optional[str]]:
        """
        Orquesta el CU01: Iniciar sesión.
        Equivale al mensaje 'checkCredentials' del diagrama de secuencia.
        """
        especialista = self.especialista_repository.get_especialista(username)

        if not especialista:
            return False, "Usuario o contraseña incorrectos"

        valid_credentials = especialista.check_password(password_plana)

        if valid_credentials:
            token_jwt = self._generar_token_jwt(especialista)
            return True, token_jwt

        return False, "Usuario o contraseña incorrectos"

    def _generar_token_jwt(self, especialista) -> str:
        payload = {
            "sub": especialista.username,
            "dni": especialista.dni,
            "role": "especialista",
            "exp": datetime.now(timezone.utc) + timedelta(hours=8)
        }
        secret_key = current_app.config['SECRET_KEY']
        return jwt.encode(payload, secret_key, algorithm="HS256")
