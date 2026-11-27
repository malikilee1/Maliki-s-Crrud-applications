"""FastAPI entry point. Run with: uvicorn app.main:app --reload"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import create_db_and_tables
from app.routers import books


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="Book API", version="1.0.0", lifespan=lifespan)
app.include_router(books.router)


@app.get("/")
def root():
    return {"message": "Book API is running. Visit /docs for the interactive docs."}
