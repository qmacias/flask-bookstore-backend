from typing import final
from pydantic import field_validator

from src.contexts.backoffice.shared.domain.fields.Immutable import Immutable

MAX_SIZE = 10 * 1024 * 1024  # 10 MB (10.485.760)


@final
class ImageSize(Immutable):
    value: int

    @field_validator('value')
    def validate(cls, value: int) -> int:
        if value > MAX_SIZE:
            raise ValueError(f'{value} > {MAX_SIZE}')
        return value

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageSize):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageSize: value={0}>'.format(self.value)
