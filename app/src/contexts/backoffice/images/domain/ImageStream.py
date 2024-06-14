import sys

from src.contexts.backoffice.images.domain.ImageSize import ImageSize


class ImageStream(object):

    def __init__(self, value: bytes) -> None:
        self.value = value
        self._validate_stream()

    def _validate_stream(self) -> None:
        try:
            ImageSize(sys.getsizeof(self.value))
        except ValueError as e:
            raise Exception("Invalid image size: {0}".format(str(e)))

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageStream):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageStream: value={0}>'.format(self.value)
