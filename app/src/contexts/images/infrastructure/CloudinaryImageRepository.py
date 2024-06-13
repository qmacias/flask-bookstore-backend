import cloudinary.uploader

from src.contexts.images.domain.Image import Image
from src.contexts.images.domain.ImageRepository import ImageRepository


class CloudinaryImageRepository(ImageRepository):

    def save(self, image: Image) -> None:
        cloudinary.uploader.upload(public_id=image.id, file=image.file, resource_type="image")
