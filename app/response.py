from fastapi.responses import JSONResponse
from typing import Any

def success_response(message: str,data: Any ,status_code: int):
    return JSONResponse(
        status_code=status_code,
        content={
            "success":True,
            "message":message,
            "data":data,
            "status_code":status_code
        }
    )

def error_response(message: str,data: Any | list[Any] ,status_code: int, err = None):
    resp_body = {
        "success":False,
        "message":message,
        "data":data,
        "status_code":status_code,
    }
    if err is not None:
        resp_body.update(
            error_message = err
        )

    print(resp_body)
    return JSONResponse(
        status_code=status_code,
        
        content=resp_body
    )