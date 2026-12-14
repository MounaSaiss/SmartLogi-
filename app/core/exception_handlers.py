#Transform les execeptions python en responses HTTP JSON 


from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import SDMSException


async def sdms_exception_handler(
    request: Request,
    exc: SDMSException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.message,
            "status_code": exc.status_code
        }
    )
