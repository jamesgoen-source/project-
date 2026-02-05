"""Data models for wellness resources."""

from enum import Enum
from typing import Optional
from pydantic import BaseModel, HttpUrl
from datetime import datetime


class ResourceCategory(str, Enum):
    """Categories for men's wellness resources."""

    MENTAL_HEALTH = "mental_health"
    PHYSICAL_HEALTH = "physical_health"
    SUPPORT_GROUPS = "support_groups"
    COUNSELING = "counseling"
    FITNESS = "fitness"
    NUTRITION = "nutrition"
    ADDICTION_RECOVERY = "addiction_recovery"
    RELATIONSHIPS = "relationships"
    CAREER_STRESS = "career_stress"
    FATHERHOOD = "fatherhood"
    GENERAL_WELLNESS = "general_wellness"


class WellnessResource(BaseModel):
    """Model representing a men's wellness resource."""

    title: str
    url: str
    description: Optional[str] = None
    category: ResourceCategory
    source: str
    organization: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    location: Optional[str] = None
    is_free: Optional[bool] = None
    tags: list[str] = []
    scraped_at: datetime = datetime.now()

    def to_dict(self) -> dict:
        """Convert resource to dictionary."""
        return {
            "title": self.title,
            "url": self.url,
            "description": self.description,
            "category": self.category.value,
            "source": self.source,
            "organization": self.organization,
            "phone": self.phone,
            "email": self.email,
            "location": self.location,
            "is_free": self.is_free,
            "tags": self.tags,
            "scraped_at": self.scraped_at.isoformat(),
        }
