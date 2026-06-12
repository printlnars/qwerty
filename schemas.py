from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel):
    full_name: str

class UserResponse(BaseModel):
    id: int
    full_name: str

    model_config = ConfigDict(from_attributes=True)

class PassEventCreate(BaseModel):
    user_id: int
    direction: Literal["IN", "OUT"]

class PassEventResponse(BaseModel):
    id: int
    user_id: int
    timestamp: datetime
    direction: Literal["IN", "OUT"]

    model_config = ConfigDict(from_attributes=True)
