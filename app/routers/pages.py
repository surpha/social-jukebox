from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import Space

router = APIRouter(tags=["pages"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def landing_page(request: Request):
    return templates.TemplateResponse("landing.html", {"request": request})


@router.get("/join", response_class=HTMLResponse)
async def join_space(request: Request, code: str = "", db: AsyncSession = Depends(get_db)):
    code = code.strip()
    if len(code) != 6 or not code.isascii() or not code.isalnum():
        error = "Enter the six letters or numbers in your space code."
    else:
        code = code.upper()
        if await db.scalar(select(Space.id).where(Space.code == code)):
            return RedirectResponse(f"/s/{code}", status_code=303)
        error = "Space not found. Check the code with your host."

    return templates.TemplateResponse("landing.html", {
        "request": request, "join_error": error, "code": code[:6],
    }, status_code=400)


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})


@router.get("/s/{code}", response_class=HTMLResponse)
async def space_page(request: Request, code: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Space).where(Space.code == code))
    space = result.scalar_one_or_none()
    if not space:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Space not found")

    return templates.TemplateResponse("space.html", {
        "request": request,
        "space_name": space.name,
        "space_code": space.code,
    })
