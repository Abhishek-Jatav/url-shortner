from abc import ABC, abstractmethod
from app.domain.entities.link import Link

class LinkRepository(ABC):

    @abstractmethod
    async def create_link(self, link: Link):
        pass

    @abstractmethod
    async def get_by_alias(self, alias: str):
        pass

    @abstractmethod
    async def get_by_code(self, code: str):
        pass