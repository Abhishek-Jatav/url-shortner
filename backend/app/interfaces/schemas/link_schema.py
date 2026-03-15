from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CreateLinkRequest(BaseModel):

    original_url: str
    custom_alias: Optional[str] = None
    password: Optional[str] = None
    expires_at: Optional[datetime] = None