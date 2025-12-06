# coding: cp1251

from Attraction import Attraction
from typing import Self

#атракціон в приміщенні
class IndoorAttraction(Attraction):
    __slots__ = ()

    def __init__(
            self,
            name: str,
            price: float
    ) -> None:
        super().__init__(
            name = name,
            price = price
        )

    def get_attraction_type(self) -> str:
        return "Indoor"

    def write_attraction_type(self) -> str:
        #Indoor   |   name    |   price
        return f"Indoor|{self._name}|{self._price}"

    def clone(self) -> Self:
        return IndoorAttraction(
            name = self._name,
            price = self._price
        )