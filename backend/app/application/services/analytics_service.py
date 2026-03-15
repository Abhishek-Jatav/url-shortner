from user_agents import parse
from app.infrastructure.repositories.analytics_repository import AnalyticsRepository


class AnalyticsService:

    def __init__(self):
        self.repo = AnalyticsRepository()

    async def track(self, short_code, request):

        ip = request.client.host

        user_agent_string = request.headers.get("user-agent")

        ua = parse(user_agent_string)

        browser = ua.browser.family
        device = "Mobile" if ua.is_mobile else "Desktop"

        country = "Unknown"  # will improve later with GeoIP

        await self.repo.log_click(
            short_code=short_code,
            ip=ip,
            browser=browser,
            device=device,
            country=country
        )