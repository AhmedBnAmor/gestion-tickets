from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.tickets_routes import router as tickets_router
from app.db.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Ticket Management API", version="0.1.0", lifespan=lifespan)


app.include_router(tickets_router)
