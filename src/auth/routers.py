from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.responses import JSONResponse
from .schemas import UserModel,UserCreateModel,UserLoginModel
from src.db.main import get_ssession
from .service import UserService
from .utils import verify_password,create_access_token
from datetime import datetime,timedelta
from .dependencies import RefreshTokenBearer



user_service = UserService()
auth_router = APIRouter()
REFRESH_TOKEN_EXPIRY = 2

@auth_router.post("/signup")
async def create_user_account(
        user_data:UserCreateModel,
        session: AsyncSession = Depends(get_ssession)
):
    # 先判断用户是否已经存在
    result = await user_service.user_exists(user_data.email,session)
    if result:
        raise HTTPException(status_code=403,detail="User already exists")
    new_user = await user_service.create_user(user_data,session)
    return new_user

@auth_router.post("/login")
async def login_users(user_data: UserLoginModel,session: AsyncSession = Depends(get_ssession)):
    email = user_data.email
    password = user_data.password
    user = await user_service.user_exists(email,session)
    if user is not None:
        password_valid = verify_password(password, user.password)
        if password_valid:
            access_token = create_access_token(
                user_data={
                    "email": email,
                    "user_id": str(user.uid)
                }
            )
            refresh_token = create_access_token(
                user_data={
                    "email": email,
                    "user_uid": str(user.uid),
                },
                refresh=True,
                expiry=timedelta(days=REFRESH_TOKEN_EXPIRY)
            )
            return JSONResponse(
                content={
                    "access_token": access_token,
                    "refresh_token": refresh_token,
                    "message": "Logged in successfully",
                    "user": {
                        "uid": str(user.uid), #json不认识uuid类型
                        "email": user.email
                    }
                }
            )
        else:
            raise HTTPException(status_code=403,detail="Incorrect email or password")
    else:
        raise HTTPException(status_code=403,detail="Incorrect email or password")
# 前端自动调用 /refresh_token 接口
@auth_router.get("/refresh_token")
async def get_new_access_token(
    token_details:dict = Depends(RefreshTokenBearer())
):
    expiry_timestamp =  token_details["exp"]
    if datetime.fromtimestamp(expiry_timestamp) > datetime.now():
        new_access_token = create_access_token(
        user_data = token_details["user"]
        )
        return JSONResponse(
            content={
                "access_token": new_access_token
            }
        )
    raise HTTPException(status_code=401,detail="Refresh token expired. Please login again.")
