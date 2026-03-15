from fastapi import APIRouter
from app.application.use_cases.get_analytics import GetAnalytics

router = APIRouter()


@router.get("/analytics/{code}")
async def total_clicks(code: str):
    analytics = GetAnalytics()
    return await analytics.total_clicks(code)


@router.get("/analytics/{code}/daily")
async def daily_clicks(code: str):
    analytics = GetAnalytics()
    return await analytics.daily_clicks(code)


@router.get("/analytics/{code}/devices")
async def device_stats(code: str):
    analytics = GetAnalytics()
    return await analytics.device_stats(code)