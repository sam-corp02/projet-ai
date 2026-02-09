from pydantic import BaseModel
from typing import List

class InterestPayload(BaseModel):
    interests: List[str]
