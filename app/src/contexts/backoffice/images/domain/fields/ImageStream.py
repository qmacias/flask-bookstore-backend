import sys
import logging

from typing import final
from pydantic import field_validator

from src.contexts.backoffice.shared.domain.fields.Immutable import Immutable
from src.contexts.backoffice.images.domain.fields.ImageSize import ImageSize
from src.contexts.backoffice.images.domain.fields.InvalidImageSize import InvalidImageSize


@final
class ImageStream(Immutable):
    value: bytes

    @field_validator('value')
    def validate(cls, value: bytes) -> bytes:
        size: int = sys.getsizeof(value)
        try:
            ImageSize(value=size)
        except ValueError as e:
            logging.error('ValueError: {0}'.format(str(e)))
            raise InvalidImageSize(size) from e
        return value

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageStream):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageStream: value={0}>'.format(self.value)
