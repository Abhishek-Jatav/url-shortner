from app.infrastructure.database.mongo import mongodb

class GetLinks:

    def __init__(self):
        self.links = mongodb.db["links"]
        self.analytics = mongodb.db["analytics"]

    async def execute(self):

        result = []

        async for link in self.links.find():

            clicks = await self.analytics.count_documents(
                {"short_code": link["short_code"]}
            )

            result.append({
                "short_code": link["short_code"],
                "original_url": link["original_url"],
                "created_at": link["created_at"],
                "clicks": clicks
            })

        return result