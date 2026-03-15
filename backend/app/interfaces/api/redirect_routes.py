from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse
from app.application.use_cases.redirect_url import RedirectURL

router = APIRouter()


@router.get("/{code:regex(^[a-zA-Z0-9]{6,}$)}")
async def redirect(code: str, request: Request):

    use_case = RedirectURL()

    url = await use_case.execute(code, request)

    if not url:
        raise HTTPException(status_code=404, detail="Link not found or expired")

    return RedirectResponse(url)