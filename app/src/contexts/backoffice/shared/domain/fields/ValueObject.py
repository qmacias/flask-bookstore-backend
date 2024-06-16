from abc import ABC
from typing import TypeVar
from decimal import Decimal
from datetime import datetime

from src.contexts.backoffice.shared.domain.fields.mixins.HashableMixin import HashableMixin
from src.contexts.backoffice.shared.domain.fields.mixins.ImmutableMixin import ImmutableMixin

Primitives = TypeVar('Primitives', bound=str | int | float | bool | bytes | Decimal | datetime)


class ValueObject(ImmutableMixin, HashableMixin[Primitives], ABC):
    value: Primitives  # --> To improve MRO (Method Resolution Order) for IDE
