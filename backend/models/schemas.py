from pydantic import BaseModel
from typing import Optional, List
from datetime import date


# ----- Auth -----
class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


# ----- Chat -----
class ChatRequest(BaseModel):
    query: str


class ChatResponse(BaseModel):
    answer: str
    source: str  # "sql", "rag", or "both"
    language: str


# ----- Dashboard -----
class DashboardStats(BaseModel):
    role: str
    stats: dict


# ----- Documents -----
class NoticeResponse(BaseModel):
    id: str
    title: str
    category: Optional[str] = None
    content: Optional[str] = None
    file_url: Optional[str] = None
    posted_on: Optional[str] = None
    target_audience: Optional[str] = None


class NoticeListResponse(BaseModel):
    notices: List[NoticeResponse]
