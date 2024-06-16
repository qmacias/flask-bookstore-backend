from typing import final
from pydantic import field_validator

from src.contexts.backoffice.shared.domain.fields.ValueObject import ValueObject

MAX_SIZE = 10 * 1024 * 1024  # 10 MB (10.485.760)


@final
class ImageSize(ValueObject[int]):

    @field_validator('value')
    def validate(cls, value: int) -> int:
        if value > MAX_SIZE:
            raise ValueError(f'{value} > {MAX_SIZE}')
        return value

    def __repr__(self) -> str:
        return '<ImageSize: value={0}>'.format(self.value)
