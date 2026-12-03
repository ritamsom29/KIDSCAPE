from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)
    role: Literal["child", "parent"] = "child"
    child_name: Optional[str] = "Young Reader"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class DemoLoginRequest(BaseModel):
    role: Literal["child", "parent", "admin"] = "child"


class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str
    child_name: Optional[str] = None
    daily_goal_minutes: int
    narration_enabled: bool
    safe_mode_only: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut
