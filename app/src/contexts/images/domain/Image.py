class Image:

    @staticmethod
    def create_image(
            id: str,
            file: bytes,
    ) -> 'Image':
        image = Image(id, file)

        return image

    def __init__(
            self,
            id: str,
            file: bytes,
    ) -> None:
        self._id = id
        self._file = file

    def __repr__(self):
        return '<Image: file={0}>'.format(self._file)

    @property
    def id(self):
        return self._id

    @property
    def file(self):
        return self._file

    def __eq__(self, other):
        if not isinstance(other, Image):
            return False
        return (self._id == other.id
                and self._file == other.file)

    def __hash__(self):
        return hash((self._id, self._file))
