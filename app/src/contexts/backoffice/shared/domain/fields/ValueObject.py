from abc import ABC
from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel
from typing import TypeVar, Generic


class ImmutableMixin(BaseModel, ABC):

    class Config:
        frozen = True


T = TypeVar('T')


class HashableMixin(Generic[T], ABC):
    value: T

    def __init__(self, value: T):
        self.value = value

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return self.value == other.value
        return False

    def __hash__(self):
        return hash((self.__class__, self.value))


Primitives = TypeVar('Primitives', bound=str | int | float | bool | Decimal | datetime)


class ValueObject(ImmutableMixin, HashableMixin[Primitives], ABC):
    value: Primitives  # --> For improving MRO (Method Resolution Order)
