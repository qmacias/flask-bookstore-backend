from cloudinary import config, uploader

from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.fields.ImageId import ImageId
from src.contexts.backoffice.images.domain.ImageNotExist import ImageNotExist
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository
from src.contexts.backoffice.images.infrastructure.CloudinaryImageEnviron import CloudinaryImageEnviron


class CloudinaryImageRepository(ImageRepository):

    def __init__(self, environ: CloudinaryImageEnviron) -> None:
        config(
            cloud_name=environ.cloud_name,
            api_key=environ.api_key,
            api_secret=environ.api_secret,
            secure=environ.secure,
        )

    def save(self, image: Image) -> None:
        options = {
            'overwrite': True,
            'public_id': image.id,
            'resource_type': 'image',
        }

        uploader.upload(file=image.stream, **options)

    def delete(self, id: ImageId) -> None:
        response = uploader.destroy(id.value, invalidate=True)

        if response.get('result') == 'not found':
            raise ImageNotExist(id.value)
