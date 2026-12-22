from enum import StrEnum

USERS_COLLECTION = "users"


class Role(StrEnum):
    CONSUMER = "consumer"
    MERCHANT = "merchant"
    ADMIN = "admin"
