# coding: cp1251

#спільна допустима температура для Outdoor атракціонів
class TemperatureIntersection:
    __slots__ = (
        "min_temperature",
        "max_temperature",
        "is_found"
    )

    def __init__(
            self,
            min_temperature: float = 0.0,
            max_temperature: float = 0.0,
            #true - якщо є перетин і хоча б один атракціон
            is_found: bool = False
    ) -> None:
        self.min_temperature: float = min_temperature
        self.max_temperature: float = max_temperature
        self.is_found: bool = is_found