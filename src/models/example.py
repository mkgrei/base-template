"""Example Pydantic models."""

from datetime import datetime
from typing import Optional

from pydantic import Field

from .base import BaseModel


class ExampleModel(BaseModel):
    """Example model demonstrating Pydantic usage."""

    name: str = Field(..., min_length=1, max_length=100, description="Name of the item")
    description: Optional[str] = Field(None, description="Optional description")
    value: float = Field(..., ge=0, description="Numeric value (must be >= 0)")
    created_at: datetime = Field(
        default_factory=datetime.now, description="Creation timestamp"
    )
    tags: list[str] = Field(default_factory=list, description="List of tags")

    def __str__(self) -> str:
        """String representation."""
        return f"{self.name} (value: {self.value})"
