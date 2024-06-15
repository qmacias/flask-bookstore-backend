import uuid
import logging

from src.contexts.backoffice.images.domain.values.InvalidImageId import InvalidImageId


class ImageId(object):

    def __init__(self, value: str) -> None:
        self.value = value
        self._validate_id()

    def _validate_id(self) -> None:
        try:
            uuid.UUID(self.value, version=4)
        except ValueError as e:
            logging.error('ValueError: {0}'.format(str(e)))
            raise InvalidImageId(self.value) from e

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageId):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageId: value={0}>'.format(self.value)
