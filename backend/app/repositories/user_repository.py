from google.api_core.exceptions import AlreadyExists

from app.core.constants import USERS_COLLECTION
from app.core.firebase import get_db


def find_by_uid(uid: str) -> dict | None:
    snapshot = get_db().collection(USERS_COLLECTION).document(uid).get()
    return snapshot.to_dict() if snapshot.exists else None


def create(user: dict) -> bool:
    """Return False jika user sudah ada. create() Firestore bersifat atomik."""
    try:
        get_db().collection(USERS_COLLECTION).document(user["uid"]).create(user)
    except AlreadyExists:
        return False
    return True
