from pydantic import BaseModel
from typing import List

class AgeRequest(BaseModel):
    birth_years: List[int]
