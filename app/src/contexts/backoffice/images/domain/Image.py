from src.contexts.backoffice.images.domain.ImageId import ImageId


class Image:

    @staticmethod
    def create(
            id: str,
            stream: bytes,
    ) -> 'Image':
        image = Image(
            ImageId(id), stream
        )

        return image

    def __init__(
            self,
            id: ImageId,
            stream: bytes,
    ) -> None:
        self._id = id
        self._stream = stream

    def __repr__(self):
        return '<Image: stream={0}>'.format(self._stream)

    @property
    def id(self):
        return self._id.value

    @property
    def stream(self):
        return self._stream

    def __hash__(self):
        return hash((self._id, self._stream))

    def __eq__(self, other):
        if not isinstance(other, Image):
            return False
        return (self._id == other.id
                and self._stream == other.stream)
