from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.core.enums import TicketStatus


class TicketCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1)
    status: TicketStatus = Field(default=TicketStatus.OPEN)


class TicketUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, min_length=1)
    status: Optional[TicketStatus] = None


class TicketOut(BaseModel):
    id: int
    title: str
    description: str
    status: TicketStatus
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }
