import uuid


class ImageId(object):

    def __init__(
            self,
            value: str,
    ) -> None:
        self.value = value
        self._validate_uuid()

    def _validate_uuid(self) -> None:
        try:
            uuid.UUID(self.value, version=4)
        except ValueError as e:
            raise ValueError('Invalid image id.') from e

    def __repr__(self) -> str:
        return '<ImageId: value={0}>'.format(self.value)

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(
            self, other: 'ImageId',
    ) -> bool:
        if isinstance(other, ImageId):
            return self.value == other.value
        return False
