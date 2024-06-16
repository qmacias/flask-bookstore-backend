from decimal import Decimal
from datetime import datetime
from typing import TypeVar, Generic

from src.contexts.backoffice.shared.domain.fields.Immutable import Immutable

Primitives = TypeVar('Primitives', bound=str | int | float | bool | Decimal | datetime)


class ValueObject(Immutable, Generic[Primitives]):
    value: Primitives
