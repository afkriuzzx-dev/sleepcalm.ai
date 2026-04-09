from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str = Field(..., min_length=2, max_length=120)
    password: str = Field(..., min_length=8, max_length=128)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    user_id: int
    full_name: str
    language: str


class ProfilePayload(BaseModel):
    sleep_hours: Optional[str] = None
    bedtime: Optional[str] = None
    wake_time: Optional[str] = None
    issue_type: Optional[str] = None
    caffeine: Optional[str] = None
    stress_level: Optional[str] = None
    notes: Optional[str] = None
    language: Optional[str] = Field(default="en", pattern="^(en|hi)$")


class ChatMessageIn(BaseModel):
    message: str = Field(..., min_length=1, max_length=5000)
    language: str = Field(default="en", pattern="^(en|hi)$")


class SafetyFlag(BaseModel):
    level: str
    reasons: List[str] = Field(default_factory=list)
    requires_human_help: bool = False


class ChatResponse(BaseModel):
    reply: str
    safety: SafetyFlag
    tools_used: List[str] = Field(default_factory=list)
    suggested_actions: List[str] = Field(default_factory=list)


class PlanResponse(BaseModel):
    summary: str
    routine: List[str]
    emergency_note: str


class CareTicketOut(BaseModel):
    id: int
    severity: str
    status: str
    summary: str
    assigned_to: Optional[str] = None


class CheckoutResponse(BaseModel):
    checkout_url: str
    mode: str


class AdminMetrics(BaseModel):
    total_users: int
    total_messages: int
    open_tickets: int
    premium_users: int
