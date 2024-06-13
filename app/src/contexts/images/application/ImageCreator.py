from src.contexts.images.domain.Image import Image
from src.contexts.images.domain.ImageRepository import ImageRepository


class ImageCreator:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def create_image(self, id: str, file: bytes) -> None:
        image = Image.create_image(id, file)

        self.repository.save(image)
