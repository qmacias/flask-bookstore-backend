from abc import ABC
from pydantic import BaseModel


class ImmutableMixin(BaseModel, ABC):

    class Config:
        frozen = True
