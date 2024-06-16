import uuid
import logging

from typing import final
from pydantic import field_validator

from src.contexts.backoffice.shared.domain.fields.Immutable import Immutable
from src.contexts.backoffice.images.domain.fields.InvalidImageId import InvalidImageId


@final
class ImageId(Immutable):
    value: str

    @field_validator('value')
    def validate(cls, value: str) -> str:
        try:
            uuid.UUID(value, version=4)
        except ValueError as e:
            logging.error('ValueError: {0}'.format(str(e)))
            raise InvalidImageId(value) from e
        return value

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageId):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageId: value={0}>'.format(self.value)
