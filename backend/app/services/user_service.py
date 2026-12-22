from datetime import UTC, datetime

from app.core.exceptions import ConflictError
from app.repositories import user_repository
from app.schemas.user import UserRegister


def register_user(uid: str, email: str, payload: UserRegister) -> dict:
    user = {
        "uid": uid,
        "email": email,
        "display_name": payload.display_name,
        "role": payload.role.value,
        "created_at": datetime.now(UTC),
    }
    if not user_repository.create(user):
        raise ConflictError("Akun sudah terdaftar")
    return user
