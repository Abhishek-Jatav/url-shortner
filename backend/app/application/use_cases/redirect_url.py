from datetime import datetime
from app.infrastructure.repositories.link_repository_impl import LinkRepositoryImpl
from app.infrastructure.redis.redis_client import redis_client
from app.application.services.analytics_service import AnalyticsService


class RedirectURL:

    def __init__(self):
        self.repo = LinkRepositoryImpl()
        self.analytics = AnalyticsService()

    async def execute(self, code: str, request):

        cache_key = f"url:{code}"

        cached = redis_client.get(cache_key)

        if cached:
            cached_url = cached.decode("utf-8")   # fix
            await self.analytics.track(code, request)
            return cached_url

        link = await self.repo.get_by_code(code)

        if not link:
            return None

        if link.get("expires_at"):
            if link["expires_at"] < datetime.utcnow():
                return None

        original_url = link["original_url"]

        redis_client.setex(cache_key, 3600, original_url)  # better cache

        await self.analytics.track(code, request)

        return original_url