from abc import ABC, abstractmethod

from src.contexts.backoffice.images.domain import Image
from src.contexts.backoffice.images.domain.fields.ImageId import ImageId


class ImageRepository(ABC):

    @abstractmethod
    def save(self, image: Image) -> None:
        raise NotImplementedError('Should be implemented.')

    @abstractmethod
    def delete(self, id: ImageId) -> None:
        raise NotImplementedError('Should be implemented.')
