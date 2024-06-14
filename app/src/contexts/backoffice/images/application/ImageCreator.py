from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class ImageCreator:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def create(self, id: str, stream: bytes) -> None:
        image = Image.create(id, stream)

        self.repository.save(image)
