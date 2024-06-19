from abc import ABC
from typing import TypeVar, Generic

T = TypeVar('T')


class HashableMixin(Generic[T], ABC):
    value: T

    def __init__(self, value: T) -> None:
        self.value = value

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: 'HashableMixin[T]') -> bool:
        if isinstance(other, self.__class__):
            return self.value == other.value
        return False

    def __hash__(self) -> int:
        return hash((self.__class__, self.value))
