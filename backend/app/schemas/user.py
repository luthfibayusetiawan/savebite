from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.core.constants import Role


class UserRegister(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    display_name: str = Field(min_length=2, max_length=60)
    # Admin sengaja tidak bisa dipilih saat registrasi
    role: Literal[Role.CONSUMER, Role.MERCHANT]


class UserResponse(BaseModel):
    uid: str
    email: EmailStr
    display_name: str
    role: Role
    created_at: datetime
