from abc import ABC, abstractmethod

from src.contexts.images.domain import Image


class ImageRepository(ABC):

    @abstractmethod
    def find(self, id: str) -> Image:
        pass

    @abstractmethod
    def save(self, image: Image) -> None:
        pass
