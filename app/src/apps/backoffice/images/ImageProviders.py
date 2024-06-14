from injector import Module, singleton, provider, Injector

from src.contexts.backoffice.images.application.ImageRemover import ImageRemover
from src.contexts.backoffice.images.application.ImageCreator import ImageCreator
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository
from src.contexts.backoffice.images.infrastructure.CloudinaryImageRepository import CloudinaryImageRepository


class ImageProviders(Module):

    @singleton
    @provider
    def image_repository(self) -> ImageRepository:
        return CloudinaryImageRepository()

    @provider
    def image_creator_usecase(self, repository: ImageRepository) -> ImageCreator:
        return ImageCreator(repository)

    @provider
    def image_remover_usecase(self, repository: ImageRepository) -> ImageRemover:
        return ImageRemover(repository)


container = Injector([ImageProviders], auto_bind=True)
