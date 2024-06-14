from abc import ABC, abstractmethod

from src.contexts.backoffice.images.domain import Image


class ImageRepository(ABC):

    @abstractmethod
    def save(self, image: Image) -> None:
        pass
