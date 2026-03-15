from app.infrastructure.database.mongo import mongodb


class GetAnalytics:

    def __init__(self):
        self.collection = mongodb.db["analytics"]

    async def total_clicks(self, code: str):

        count = await self.collection.count_documents(
            {"short_code": code}
        )

        return {"total_clicks": count}


    async def daily_clicks(self, code: str):

        pipeline = [
            {"$match": {"short_code": code}},
            {
                "$group": {
                    "_id": {
                        "$dateToString": {
                            "format": "%Y-%m-%d",
                            "date": "$clicked_at"
                        }
                    },
                    "count": {"$sum": 1}
                }
            },
            {"$sort": {"_id": 1}}
        ]

        result = []

        async for doc in self.collection.aggregate(pipeline):
            result.append({
                "date": doc["_id"],
                "clicks": doc["count"]
            })

        return result


    async def device_stats(self, code: str):

        pipeline = [
            {"$match": {"short_code": code}},
            {
                "$group": {
                    "_id": "$device",
                    "count": {"$sum": 1}
                }
            }
        ]

        result = []

        async for doc in self.collection.aggregate(pipeline):
            result.append({
                "device": doc["_id"],
                "clicks": doc["count"]
            })

        return result