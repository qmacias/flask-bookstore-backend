from abc import ABC, abstractmethod

from src.contexts.image.domain import Image


class ImageRepository(ABC):

    @abstractmethod
    def save(self, image: Image) -> None:
        pass
