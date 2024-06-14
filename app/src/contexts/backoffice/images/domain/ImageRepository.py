from abc import ABC, abstractmethod

from src.contexts.backoffice.images.domain import Image


class ImageRepository(ABC):

    @abstractmethod
    def delete(self, id: str) -> None:
        raise NotImplementedError('Should be implemented.')

    @abstractmethod
    def save(self, image: Image) -> None:
        raise NotImplementedError('Should be implemented.')
