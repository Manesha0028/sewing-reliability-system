"""Machine database model."""
from typing import Optional
from datetime import datetime

class Machine:
    """Machine entity."""
    
    def __init__(
        self,
        id: str,
        name: str,
        location: str,
        manufacture_year: int,
        status: str = "active",
        created_at: datetime = None
    ):
        self.id = id
        self.name = name
        self.location = location
        self.manufacture_year = manufacture_year
        self.status = status
        self.created_at = created_at or datetime.utcnow()
