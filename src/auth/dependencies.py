# dependencies 是放 FastAPI 依赖注入函数的地方，给路由用
# 专门写 Depends() 里用的那些函数，用来做请求级别的验证和数据注入
from fastapi import Request, HTTPException,status
from fastapi.security import HTTPBearer
from src.auth.utils import decode_token


class TokenBearer(HTTPBearer):
    # auto_error=True：如果请求头里没带 Authorization: Bearer ...，自动返回 403 错误，不用自己写判断
    def __init__(self, auto_error=True):
        super().__init__(auto_error=auto_error)

    async def __call__(self, request: Request):
        creds = await super().__call__(request)
        token = creds.credentials
        token_data = decode_token(token)
        if not token_data:
            raise HTTPException(
                status_code = status.HTTP_403_FORBIDDEN,
                detail = "Could not validate credentials"
            )
        self.verify_token_data(token_data)
        return token_data

    def verify_token_data(self, token_data: dict):
        raise NotImplementedError(
            "请在子类重写该方法"
        )

class AccessTokenBearer(TokenBearer):
    def verify_token_data(self, token_data: dict):
        if token_data and token_data["refresh"]:
            raise HTTPException(
                status_code = status.HTTP_403_FORBIDDEN,
                detail = "Could not validate credentials"
            )

class RefreshTokenBearer(TokenBearer):
    def verify_token_data(self, token_data: dict):
        if token_data and not token_data["refresh"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Provide a valid refresh token",
            )