"""Minimal data-contract definitions. Provider-specific adapters come later."""
from dataclasses import dataclass
from typing import Literal

Permission = Literal["synthetic", "authorized_internal", "redistributable"]

@dataclass(frozen=True)
class DatasetContract:
    source_id: str
    permission: Permission
    schema_version: str
    units: str = "court_feet"
    coordinate_system: str = "NBA_full_court"
    can_redistribute: bool = False

    def assert_public_safe(self) -> None:
        if self.permission != "synthetic" and not self.can_redistribute:
            raise PermissionError("This dataset is not approved for public redistribution.")
