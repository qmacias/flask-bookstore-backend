from src.contexts.images.domain.Image import Image
from src.contexts.images.domain.ImageRepository import ImageRepository


class ImageCreator:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def create_image(self, id: str, stream: bytes) -> None:
        image = Image.create_image(id, stream)

        self.repository.save(image)
