from fastapi import APIRouter
from app.application.use_cases.get_links import GetLinks

router = APIRouter(prefix="/links", tags=["Links"])

@router.get("")
async def get_links():
    use_case = GetLinks()
    return await use_case.execute()