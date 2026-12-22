from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from firebase_admin import auth

from app.core.constants import Role
from app.core.exceptions import ForbiddenError, NotFoundError, UnauthorizedError
from app.repositories import user_repository

bearer_scheme = HTTPBearer(auto_error=False)


def get_token_claims(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:
    """Verifikasi ID Token. Dipakai register, saat profil belum ada."""
    if credentials is None:
        raise UnauthorizedError("Token tidak ditemukan")
    try:
        return auth.verify_id_token(credentials.credentials)
    except (ValueError, auth.InvalidIdTokenError) as error:
        raise UnauthorizedError() from error


def get_current_user(claims: dict = Depends(get_token_claims)) -> dict:
    user = user_repository.find_by_uid(claims["uid"])
    if user is None:
        raise NotFoundError("Profil belum terdaftar")
    return user


def require_role(*roles: Role):
    def check_role(user: dict = Depends(get_current_user)) -> dict:
        if user["role"] not in roles:
            raise ForbiddenError()
        return user

    return check_role


require_consumer = require_role(Role.CONSUMER)
require_merchant = require_role(Role.MERCHANT)
require_admin = require_role(Role.ADMIN)
