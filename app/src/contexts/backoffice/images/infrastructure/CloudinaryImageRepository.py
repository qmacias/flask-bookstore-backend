import cloudinary.uploader

from src.contexts.backoffice.images.domain.Image import Image
from src.contexts.backoffice.images.domain.ImageId import ImageId
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository


class CloudinaryImageRepository(ImageRepository):

    def delete(
            self,
            id: ImageId,
    ) -> None:
        cloudinary.uploader.destroy(id.value)

    def save(
            self,
            image: Image,
    ) -> None:
        print("Image has been saved!")
        # cloudinary.uploader.upload(
        #     image.stream, public_id=image.id, resource_type="image", overwrite=True
        # )
