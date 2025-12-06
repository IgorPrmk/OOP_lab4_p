# coding: cp1251

from abc import ABC, abstractmethod
from typing import Self

#абстрактний атракціон
class Attraction(ABC):
    __slots__ = (
        "_name",
        "_price"
    )

    def __init__(
            self,
            name: str,
            price: float
    ) -> None:
        self._name: str = name
        self._price: float = price

    def get_name(self) -> str:
        return self._name

    def get_price(self) -> float:
        return self._price

    def set_name(
            self,
            name: str
    ) -> None:
        self._name: str = name

    def set_price(
            self,
            price: float
    ) -> None:
        self._price: float = price

    def print(self) -> str:
        return f"{self._name} ${self._price:g}"

    @abstractmethod
    def get_attraction_type(self) -> str: ...

    #правильний запис атракціону у файл відповідно до типу
    @abstractmethod
    def write_attraction_type(self) -> str: ...

    @abstractmethod
    def clone(self) -> Self:  ...