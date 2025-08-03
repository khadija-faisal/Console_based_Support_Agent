# context.py
from pydantic import BaseModel

class UserInfo(BaseModel):
    name: str
    is_premium: bool
    issue_type: str = None