from fastapi import HTTPException, status


class UnauthorizedError(HTTPException):
    def __init__(self, detail: str = "Token tidak valid atau kedaluwarsa"):
        super().__init__(
            status.HTTP_401_UNAUTHORIZED, detail, {"WWW-Authenticate": "Bearer"}
        )


class ForbiddenError(HTTPException):
    def __init__(self, detail: str = "Akses ditolak"):
        super().__init__(status.HTTP_403_FORBIDDEN, detail)


class NotFoundError(HTTPException):
    def __init__(self, detail: str = "Data tidak ditemukan"):
        super().__init__(status.HTTP_404_NOT_FOUND, detail)


class ConflictError(HTTPException):
    def __init__(self, detail: str = "Data sudah ada"):
        super().__init__(status.HTTP_409_CONFLICT, detail)
