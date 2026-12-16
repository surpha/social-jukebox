import asyncio
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text
from fastapi.staticfiles import StaticFiles

from app.config import get_settings
from app.database import async_session, init_db
from app.engine import engine_manager
from app.routers import auth_routes, pages, queue, spaces, spotify
from app.spotify_client import close_http

settings = get_settings()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing database...")
    await init_db()
    await engine_manager.restart_active()

    yield

    await engine_manager.stop_all()
    await close_http()
    logger.info("Shutdown complete.")


app = FastAPI(title=settings.app_name, version="2.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.app_url.rstrip("/")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(pages.router)
app.include_router(auth_routes.router)
app.include_router(spotify.router)
app.include_router(spaces.router)
app.include_router(queue.router)


@app.api_route("/health", methods=["GET", "HEAD"])
async def health():
    """Liveness probe for Render and uptime pingers."""
    return {"status": "ok"}


async def _check_database():
    async with async_session() as db:
        await db.execute(text("SELECT 1"))


@app.api_route("/health/db", methods=["GET", "HEAD"])
async def database_health():
    """Probe the application database independently of Render's liveness check."""
    headers = {"Cache-Control": "no-store"}
    try:
        await asyncio.wait_for(_check_database(), timeout=5)
    except Exception as exc:
        logger.warning("Database health check failed (%s)", type(exc).__name__)
        return JSONResponse({"status": "unavailable"}, status_code=503, headers=headers)
    return JSONResponse({"status": "ok"}, headers=headers)
