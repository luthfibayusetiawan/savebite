import firebase_admin
from firebase_admin import credentials, firestore

from app.core.config import get_settings


def init_firebase() -> None:
    if firebase_admin._apps:
        return
    settings = get_settings()
    certificate = credentials.Certificate(settings.firebase_credentials_path)
    firebase_admin.initialize_app(
        certificate, {"storageBucket": settings.firebase_storage_bucket}
    )


def get_db():
    return firestore.client()
