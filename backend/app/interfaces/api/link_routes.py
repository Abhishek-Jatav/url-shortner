from fastapi import APIRouter
from app.interfaces.schemas.link_schema import CreateLinkRequest
from app.application.use_cases.create_short_url import CreateShortURL
from app.config import settings

router = APIRouter()

@router.post("/shorten")
async def create_short_link(data: CreateLinkRequest):

    use_case = CreateShortURL()

    code = await use_case.execute(
        original_url=data.original_url,
        custom_alias=data.custom_alias,
        password=data.password,
        expires_at=data.expires_at
    )

    return {
        "short_url": f"{settings.BASE_URL}/{code}"
    }