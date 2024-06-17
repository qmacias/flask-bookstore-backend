import cloudinary
import cloudinary.uploader
import cloudinary.api

from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageId import ImageId
from src.contexts.backoffice.images.domain.ImageNotExist import ImageNotExist
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository
from src.contexts.backoffice.images.infrastructure.CloudinaryImageEnviron import CloudinaryImageEnviron


class CloudinaryImageRepository(ImageRepository):

    def __init__(self, environ: CloudinaryImageEnviron) -> None:
        cloudinary.config(
            cloud_name=environ.cloud_name,
            api_key=environ.api_key,
            api_secret=environ.api_secret,
            api_proxy=environ.api_proxy,
            secure=environ.secure,
        )

    def save(self, image: Image) -> None:
        options = {
            'overwrite': True,
            'public_id': image.id,
            'resource_type': 'image',
        }

        cloudinary.uploader.upload(file=image.stream, **options)

    def delete(self, id: ImageId) -> None:
        response = cloudinary.uploader.destroy(id.value, invalidate=True)

        if response.get('result') == 'not found':
            raise ImageNotExist(id.value)
