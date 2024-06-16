from src.contexts.backoffice.images.domain.fields.ImageId import ImageId
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class ImageRemover:

    def __init__(self, repository: ImageRepository) -> None:
        self.repository = repository

    def remove(self, id: str) -> None:
        image_id = ImageId(value=id)

        self.repository.delete(image_id)
