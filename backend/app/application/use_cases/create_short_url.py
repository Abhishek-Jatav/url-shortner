import bcrypt
from app.domain.entities.link import Link
from app.application.services.code_generator import generate_short_code
from app.infrastructure.repositories.link_repository_impl import LinkRepositoryImpl


class CreateShortURL:

    def __init__(self):
        self.repo = LinkRepositoryImpl()

    async def execute(self, original_url, custom_alias=None, password=None, expires_at=None):

        short_code = custom_alias if custom_alias else generate_short_code()

        password_hash = None

        if password:
            password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        link = Link(
            short_code=short_code,
            original_url=original_url,
            custom_alias=custom_alias,
            password_hash=password_hash,
            expires_at=expires_at
        )

        await self.repo.create_link(link)

        return short_code