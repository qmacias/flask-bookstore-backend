import cloudinary.uploader

from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageId import ImageId
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class CloudinaryImageRepository(ImageRepository):

    def save(self, image: Image) -> None:
        options = {
            'overwrite': True,
            'public_id': image.id,
            'resource_type': 'image',
        }

        cloudinary.uploader.upload(file=image.stream, **options)

    def delete(self, id: ImageId) -> None:
        cloudinary.uploader.destroy(id.value)
