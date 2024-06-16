from src.contexts.backoffice.images.domain.fields.ImageId import ImageId
from src.contexts.backoffice.images.domain.fields.ImageStream import ImageStream


class Image:

    @staticmethod
    def create(id: str, stream: bytes) -> 'Image':
        image = Image(ImageId(value=id), ImageStream(value=stream))

        return image

    def __init__(self, id: ImageId, stream: ImageStream) -> None:
        self._id = id
        self._stream = stream

    @property
    def id(self) -> str:
        return self._id.value

    @property
    def stream(self) -> bytes:
        return self._stream.value

    def __hash__(self) -> int:
        return hash((self._id, self._stream))

    def __eq__(self, other) -> bool:
        if isinstance(other, Image):
            return (self._id == other.id
                    and self._stream == other.stream)
        return False

    def __repr__(self) -> str:
        return '<Image: stream={0}>'.format(self._stream)
