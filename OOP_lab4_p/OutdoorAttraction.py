# coding: cp1251

from Attraction import Attraction
from typing import Self

#атракціон на вулиці з допустимою температурою
class OutdoorAttraction(Attraction):
    __slots__ = (
        "_min_temperature",
        "_max_temperature"
    )

    def __init__(
            self,
            name: str,
            price: float,
            min_temperature: float,
            max_temperature: float
    ) -> None:
        super().__init__(
            name = name,
            price = price
        )

        if min_temperature > max_temperature:
            self._min_temperature: float = max_temperature
            self._max_temperature: float = min_temperature
        else:
            self._min_temperature: float = min_temperature
            self._max_temperature: float = max_temperature

    def get_attraction_type(self) -> str:
        return "Outdoor"

    def get_min_temperature(self) -> float:
        return self._min_temperature

    def get_max_temperature(self) -> float:
        return self._max_temperature

    #правильний запис атракціону у файл відповідно до типу
    def write_attraction_type(self) -> str:
        #Outdoor   |   name    |   price   |   min_temperature   |   max_temperature
        return f"Outdoor|{self._name}|{self._price}|{self._min_temperature}|{self._max_temperature}"

    def clone(self) -> Self:
        return OutdoorAttraction(
            name = self._name,
            price = self._price,
            min_temperature = self._min_temperature,
            max_temperature = self._max_temperature
        )

    def print(self) -> str:
        return f"{self._name} ${self._price} (temperature: {self._min_temperature} ... {self._max_temperature} C)"