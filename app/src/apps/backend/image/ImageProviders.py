from injector import Module, singleton, provider, Injector

from src.contexts.image.application.ImageUploader import ImageUploader
from src.contexts.image.domain.ImageRepository import ImageRepository
from src.contexts.image.infrastructure.CloudinaryImageRepository import CloudinaryImageRepository


class ImageProviders(Module):

    @singleton
    @provider
    def image_repository(self) -> ImageRepository:
        return CloudinaryImageRepository()

    @provider
    def image_uploader_usecase(self, repository: ImageRepository) -> ImageUploader:
        return ImageUploader(repository)


container = Injector([ImageProviders], auto_bind=True)
