# 放纯工具函数，不依赖请求、不依赖FastApi,密码哈希化，验证密码，生成token
import hashlib
from src.config import Config
import jwt, uuid, logging
from passlib.context import CryptContext
from datetime import datetime, timedelta


ACCESS_TOKEN_EXPIRE_MINUTES = 30
password_context = CryptContext(
    schemes=["bcrypt"],  # 用 bcrypt 算法加密
    deprecated="auto",  # 自动处理旧算法的兼容和升级
)


def generate_password_hash(password: str):
    # SHA256（快哈希，定长64）
    pwd_sha256 = hashlib.sha256(password.encode("utf-8")).hexdigest()
    # bcrypt:长度限制72（慢哈希，加盐，抗暴力破解）
    hashed_password = password_context.hash(pwd_sha256)
    return hashed_password


def verify_password(plain_password: str, hashed_password: str):
    pwd_sha256 = hashlib.sha256(plain_password.encode("utf-8")).hexdigest()
    # password_context.verify() 内部自动做 bcrypt 然后比较
    return password_context.verify(pwd_sha256, hashed_password)


def create_access_token(
        user_data: dict,
        expiry:timedelta = None,
        refresh: bool = False
):
    # payload是载荷
    payload = {}
    payload["user"] = user_data
    payload["exp"] = datetime.now() + (expiry if expiry is not None else timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    payload["jti"] = str(uuid.uuid4())
    payload["refresh"] = refresh
    token = jwt.encode(
        payload = payload,
        key = Config.JWT_SECRET,
        algorithm = Config.JWT_ALGORITHM
        )
    return token

def decode_token(token: str) -> dict | None:
    try:
        token_data = jwt.decode(
        jwt = token,
        key = Config.JWT_SECRET,
        algorithms = [Config.JWT_ALGORITHM]
        )
        return token_data
    except jwt.PyJWTError as e:
        logging.exception(e)
        return None

