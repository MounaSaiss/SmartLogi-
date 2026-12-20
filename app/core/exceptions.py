from fastapi import Request
from fastapi.responses import JSONResponse


class SDMSException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class ResourceNotFoundException(SDMSException):
    pass


class ResourceConflictException(SDMSException):
    pass


class AccessDeniedException(SDMSException):
    pass


class BusinessRuleException(SDMSException):
    pass


async def sdms_exception_handler(request: Request, exc: SDMSException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})