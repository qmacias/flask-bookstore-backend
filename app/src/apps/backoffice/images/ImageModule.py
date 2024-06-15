from injector import Module, singleton, provider, Injector

from src.contexts.backoffice.images.application.ImageCreator import ImageCreator
from src.contexts.backoffice.images.application.ImageRemover import ImageRemover
from src.contexts.backoffice.images.domain.ImageRepository import ImageRepository
from src.contexts.backoffice.images.infrastructure.CloudinaryImageEnviron import CloudinaryImageEnviron
from src.contexts.backoffice.images.infrastructure.CloudinaryImageRepository import CloudinaryImageRepository


class ImageModule(Module):

    @singleton
    @provider
    def image_repository(self) -> ImageRepository:
        environ = CloudinaryImageEnviron.create()
        repository = CloudinaryImageRepository(environ)

        return repository

    @provider
    def image_creator_usecase(self, repository: ImageRepository) -> ImageCreator:
        return ImageCreator(repository)

    @provider
    def image_remover_usecase(self, repository: ImageRepository) -> ImageRemover:
        return ImageRemover(repository)


container = Injector([ImageModule], auto_bind=True)
