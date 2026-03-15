from app.infrastructure.database.mongo import mongodb
from datetime import datetime

class AnalyticsRepository:

    def __init__(self):
        self.collection = mongodb.db["analytics"]

    async def log_click(self, short_code, ip, browser, device, country):

        doc = {
            "short_code": short_code,
            "ip": ip,
            "browser": browser,
            "device": device,
            "country": country,
            "clicked_at": datetime.utcnow()
        }

        await self.collection.insert_one(doc)