"""Machine schemas."""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class MachineCreate(BaseModel):
    """Schema for creating a machine."""
    name: str
    location: str
    manufacture_year: int

class MachineResponse(BaseModel):
    """Schema for machine response."""
    id: str
    name: str
    location: str
    manufacture_year: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
