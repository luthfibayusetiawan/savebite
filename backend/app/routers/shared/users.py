from fastapi import APIRouter, Depends, status

from app.core.exceptions import UnauthorizedError
from app.dependencies import get_current_user, get_token_claims
from app.schemas.user import UserRegister, UserResponse
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def register(payload: UserRegister, claims: dict = Depends(get_token_claims)):
    email = claims.get("email")
    if not email:
        raise UnauthorizedError("Akun harus memakai email")
    return user_service.register_user(claims["uid"], email, payload)


@router.get("/me", response_model=UserResponse)
def read_me(user: dict = Depends(get_current_user)):
    return user
