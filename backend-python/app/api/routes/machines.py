from fastapi import APIRouter, HTTPException
from typing import List

router = APIRouter()

@router.get("/")
async def list_machines():
    """Get all machines."""
    return {"data": [], "count": 0}

@router.get("/{machine_id}")
async def get_machine(machine_id: str):
    """Get a specific machine by ID."""
    return {"machine_id": machine_id, "status": "active"}

@router.post("/")
async def create_machine(name: str, location: str):
    """Create a new machine entry."""
    return {"machine_id": "new-id", "name": name, "location": location}
