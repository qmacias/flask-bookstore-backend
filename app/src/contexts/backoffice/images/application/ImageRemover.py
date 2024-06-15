from src.contexts.backoffice.images.domain.values.ImageId import ImageId
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class ImageRemover:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def remove(self, id: str) -> None:
        self.repository.delete(ImageId(id))
