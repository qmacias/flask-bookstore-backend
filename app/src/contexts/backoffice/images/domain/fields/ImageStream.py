import sys
import logging

from src.contexts.backoffice.images.domain.fields.ImageSize import ImageSize
from src.contexts.backoffice.images.domain.fields.InvalidImageSize import InvalidImageSize


class ImageStream(object):

    def __init__(self, value: bytes) -> None:
        self.value = value
        self._validate_stream()

    def _validate_stream(self) -> None:
        size: int = sys.getsizeof(self.value)
        try:
            ImageSize(size)
        except ValueError as e:
            logging.error('ValueError: {0}'.format(str(e)))
            raise InvalidImageSize(size) from e

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageStream):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageStream: value={0}>'.format(self.value)
