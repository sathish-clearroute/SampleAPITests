from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Category:
    id: int
    name: str

@dataclass
class Tag:
    id: int
    name: str

@dataclass
class PetSchema:
    id: int
    name: str
    status: str
    category: Optional[Category] = None
    photoUrls: List[str] = field(default_factory=list)
    tags: List[Tag] = field(default_factory=list)
