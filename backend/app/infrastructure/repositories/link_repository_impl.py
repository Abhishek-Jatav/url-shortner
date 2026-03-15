from app.infrastructure.database.mongo import mongodb
from app.domain.entities.link import Link

class LinkRepositoryImpl:

    def __init__(self):
        self.collection = mongodb.db["links"]

    async def create_link(self, link: Link):

        doc = {
            "short_code": link.short_code,
            "original_url": link.original_url,
            "created_at": link.created_at
        }

        if link.custom_alias:
            doc["custom_alias"] = link.custom_alias

        if link.password_hash:
            doc["password_hash"] = link.password_hash

        if link.expires_at:
            doc["expires_at"] = link.expires_at

        await self.collection.insert_one(doc)

        return doc


    async def get_by_alias(self, alias: str):
        return await self.collection.find_one({"custom_alias": alias})


    async def get_by_code(self, code: str):
        return await self.collection.find_one({"short_code": code})