MAX_SIZE = 10 * 1024 * 1024  # 10 MB (10.485.760)


class ImageSize(object):

    def __init__(self, value: int) -> None:
        self.value = value
        self._validate_size()

    def _validate_size(self) -> None:
        if self.value > MAX_SIZE:
            raise ValueError(f'{self.value} > {MAX_SIZE}.')

    def __hash__(self) -> int:
        return hash(self.value)

    def __eq__(self, other) -> bool:
        if isinstance(other, ImageSize):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        return '<ImageSize: value={0}>'.format(self.value)
