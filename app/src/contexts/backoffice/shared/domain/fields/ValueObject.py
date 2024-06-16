from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel
from typing import TypeVar, Generic

T = TypeVar('T')


class HashableMixin(Generic[T]):
    value: T

    def __init__(self, value: T):
        self.value = value

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return self.value == other.value
        return False

    def __hash__(self):
        return hash((self.__class__, self.value))


class ImmutableMixin(BaseModel):

    class Config:
        frozen = True


Primitives = TypeVar('Primitives', bound=str | int | float | bool | Decimal | datetime)


class ValueObject(ImmutableMixin, HashableMixin[Primitives]):
    value: Primitives  # --> For improving MRO (Method Resolution Order)
