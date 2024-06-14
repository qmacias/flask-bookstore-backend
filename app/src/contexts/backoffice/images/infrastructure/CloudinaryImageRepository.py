import cloudinary.uploader

from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class CloudinaryImageRepository(ImageRepository):

    def delete(self, id: str) -> None:
        cloudinary.uploader.destroy(id)

    def save(self, image: Image) -> None:
        cloudinary.uploader.upload(
            image.stream, public_id=image.id, resource_type="image", overwrite=True
        )
