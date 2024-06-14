from injector import Module, singleton, provider, Injector

from src.contexts.images.application.ImageUploader import ImageUploader
from src.contexts.images.domain.ImageRepository import ImageRepository
from src.contexts.images.infrastructure.CloudinaryImageRepository import CloudinaryImageRepository


class ImageProviders(Module):

    @singleton
    @provider
    def image_repository(self) -> ImageRepository:
        return CloudinaryImageRepository()

    @provider
    def image_uploader_usecase(self, repository: ImageRepository) -> ImageUploader:
        return ImageUploader(repository)


container = Injector([ImageProviders], auto_bind=True)
