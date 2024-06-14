import cloudinary.uploader

from src.contexts.image.domain.Image import Image
from src.contexts.image.domain.ImageRepository import ImageRepository


class CloudinaryImageRepository(ImageRepository):

    def save(
            self,
            image: Image,
    ) -> None:
        cloudinary.uploader.upload(
            image.stream, public_id=image.id, resource_type="image", overwrite=True
        )
