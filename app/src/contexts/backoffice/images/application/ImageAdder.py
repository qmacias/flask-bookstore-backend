from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class ImageAdder:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def add(self, id: str, stream: bytes) -> None:
        image = Image.create(id, stream)

        self.repository.save(image)
