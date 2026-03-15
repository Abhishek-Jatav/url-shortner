from datetime import datetime
from typing import Optional

class Link:
    def __init__(
        self,
        short_code: str,
        original_url: str,
        custom_alias: Optional[str] = None,
        password_hash: Optional[str] = None,
        expires_at: Optional[datetime] = None
    ):
        self.short_code = short_code
        self.original_url = original_url
        self.custom_alias = custom_alias
        self.password_hash = password_hash
        self.created_at = datetime.utcnow()
        self.expires_at = expires_at