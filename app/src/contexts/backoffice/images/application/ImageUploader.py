from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class ImageUploader:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def upload(self, id: str, stream: bytes) -> None:
        image = Image.upload(id, stream)

        self.repository.save(image)
