from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from .schemas import MOVIE, MovieCreateModel, MovieUpdateModel
from src.db.main import get_ssession
from .service import MovieService
from typing import List
from src.auth.dependencies import AccessTokenBearer


movie_router = APIRouter()
movie_service = MovieService()
access_token_bearer = AccessTokenBearer()

@movie_router.get("/", response_model=List[MOVIE])
async def get_all_movies(
        session: AsyncSession = Depends(get_ssession),
        user_details = Depends(access_token_bearer)
):
    movies = await movie_service.get_all_movies(session)
    return movies


@movie_router.get("/{movie_uid}", response_model=MOVIE)
async def get_movie(
        movie_uid: str,
        session: AsyncSession = Depends(get_ssession),
        user_details=Depends(access_token_bearer)
):
    movie = await movie_service.get_movie(session, movie_uid)
    if movie is not None:
        return movie
    raise HTTPException(status_code=404, detail="Movie not found")


@movie_router.post("/", response_model=MOVIE)
async def create_a_movie(
        movie_data: MovieCreateModel,
        session: AsyncSession = Depends(get_ssession),
        user_details=Depends(access_token_bearer)

):
    new_movie = await movie_service.create_movie(session, movie_data)
    return new_movie


@movie_router.patch("/{movie_uid}", response_model=MOVIE)
async def update_movie(
        movie_uid: str,
        movie_data: MovieUpdateModel,
        session: AsyncSession = Depends(get_ssession),
        user_details=Depends(access_token_bearer)
):
    movie = await movie_service.update_movie(session, movie_uid, movie_data)
    if movie is not None:
        return movie
    raise HTTPException(status_code=404, detail="Movie not found")


@movie_router.delete("/{movie_uid}")
async def delete_movie(
        movie_uid: str,
        session: AsyncSession = Depends(get_ssession),
        user_details=Depends(access_token_bearer)
):
    movie = await movie_service.delete_movie(session, movie_uid)
    if movie is not None:
        return "Movie deleted"
    raise HTTPException(status_code=404, detail="Movie not found")
