import random
import string
from dataclasses import dataclass, asdict, field
from typing import Optional
from datetime import datetime


@dataclass
class Note:
    id: Optional[str] = None
    title: str = ""
    content: str = ""
    is_html: bool = False
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    tilt: float = 0.0
    tab: str = "#4d7c74"

    def __post_init__(self):
        if self.id is None:
            self.id = self._generate_id()
        now = datetime.now().isoformat()
        if self.created_at is None:
            self.created_at = now
        if self.updated_at is None:
            self.updated_at = now

    @staticmethod
    def _generate_id():
        return "n_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        # Filtra apenas campos que existem no dataclass
        valid_fields = {f.name for f in cls.__dataclass_fields__.values()}
        filtered = {k: v for k, v in data.items() if k in valid_fields}
        return cls(**filtered)