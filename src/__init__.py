from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.auth.routers import auth_router
from src.movie.routers import movie_router
import uvicorn
from src.db.main import init_db


@asynccontextmanager
async def life_span(app: FastAPI):
    print("服务开始")
    await init_db()
    yield
    print("服务结束")


version = "v1"
app = FastAPI(
    version=version,
    title="Movie API",
    description="电影查询",
    lifespan=life_span
)

app.include_router(movie_router, prefix=f"/api/{version}/movies")
app.include_router(auth_router, prefix=f"/api/{version}/auth")

if __name__ == '__main__':
    uvicorn.run(app, host="127.0.0.1", port=8000)
