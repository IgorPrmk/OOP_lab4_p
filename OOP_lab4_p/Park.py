# coding: cp1251

from File import File
from Attraction import Attraction
from OutdoorAttraction import OutdoorAttraction
from TemperatureIntersection import TemperatureIntersection
from MyBaseException import MyBaseException
from NoSelectionException import NoSelectionException
from Logging import log_exception, g_current_log_language, LogLanguage
from UI import UI

#парк з атракціонами
class Park:
    __slots__ = (
        "_available_path",
        "_available",
        "_selected",
        "_temperatureIntersection"
    )

    def __init__(self) -> None:
        self._available_path: str = "available_attractions.txt"
        self._available: list[Attraction] = []
        self._selected: list[Attraction] = []
        self._temperatureIntersection: TemperatureIntersection = TemperatureIntersection()

    #завантажити список доступних атракціонів з файлу
    def load_available_attraction(self) -> bool:
        return File.load_available_attraction(
            file_path = self._available_path,
            downloaded_attractions = self._available
        )

    #зберегти список доступних атракціонів у файл
    def save_available(self) -> bool:
        try:
            return File.save_available(
                file_path = self._available_path,
                attractions = self._available
            )
        except MyBaseException as exception:
            log_exception(exception)
            return False

    #очищення списку доступних атракціонів
    def clear_available(self) -> bool:
        try:
            if File.clear_available(self._available_path):
                self._available.clear()
                return True
            return False
        except MyBaseException as exception:
            log_exception(exception)
            return False

    #отримання спільної допустимої температури для вибраних Outdoor атракціонів
    def get_temperature_intersection(self) -> TemperatureIntersection:
        return self._temperatureIntersection

    #кількість доступних атракціонів
    def get_available_count(self) -> int:
        return len(self._available)

    #додати актракціон до списку доступних атракціонів
    def add_available(
            self,
            attraction: Attraction
    ) -> None:
        self._available.append(attraction)

    #видалити конкретний доступний атракціон
    def remove_available(
            self,
            attraction_n: int
    ) -> bool:
        #якщо виходить за межі
        if attraction_n <= 0 or attraction_n > len(self._available):
            return False

        #видалення атракціону зі списку доступних атракціонів
        del self._available[attraction_n - 1]

        #збереження оновленого списку доступних атракціонів у файл
        try:
            return File.save_available(
                file_path = self._available_path,
                attractions = self._available
                )
        except MyBaseException as exception:
            log_exception(exception)
            return False

    #додати атракціон до списку вибраних атракціонів за номером із списку доступних атракціонів
    def select(
            self,
            attraction_n: int
    ) -> bool:
        #перевірка коректності номеру
        if attraction_n <= 0 or attraction_n > len(self._available):
            return False

        self._selected.append(self._available[attraction_n - 1].clone())
        return True

    #скасувати вибраний атракціон
    def remove_selected(
            self,
            attraction_n: int
    ) -> bool:
        #якщо виходить за межі
        if attraction_n <= 0 or attraction_n > len(self._selected):
            return False

        #видалення атракціону зі списку вибраних атракціонів
        del self._selected[attraction_n - 1]

        return True

    #скасувати всі вибрані атракціони
    def clear_selected(self) -> None:
        self._selected.clear()

    #вивести доступні атракціони
    def print_available(self) -> None:
        UI.print_attractions(attractions = self._available)

    #вивести вибрані атракціони
    def print_selected(self) -> None:
        UI.print_attractions(attractions = self._selected)

    #обчислення спільної допустимої температури для вибраних Outdoor атракціонів
    def common_outdoor_temperature(self) -> None:

        #скидання результату
        self._temperatureIntersection.min_temperature = 0.0
        self._temperatureIntersection.max_temperature = 0.0
        self._temperatureIntersection.is_found = False

        #прохід по вибраних атракціонах
        for currentSelected in self._selected:

            #якщо поточний атракціон не OutdoorAttraction
            if not isinstance(currentSelected, OutdoorAttraction):
                continue

            #для першого знайденого OutdoorAttraction
            if not self._temperatureIntersection.is_found:
                self._temperatureIntersection.is_found = True

                #беремо його температурний діапазон як стартовий перетин
                self._temperatureIntersection.min_temperature = currentSelected.get_min_temperature()
                self._temperatureIntersection.max_temperature = currentSelected.get_max_temperature()
            else:
                #для наступних OutdoorAttraction беремо найбільше мінімальне та найменше максимальне значення
                self._temperatureIntersection.min_temperature = max(
                    self._temperatureIntersection.min_temperature,
                    currentSelected.get_min_temperature()
                )
                self._temperatureIntersection.max_temperature = min(
                    self._temperatureIntersection.max_temperature,
                    currentSelected.get_max_temperature()
                )

        #якщо не було знайдено жодного OutdoorAttraction
        #або не було перетину
        if (not self._temperatureIntersection.is_found) or (self._temperatureIntersection.min_temperature > self._temperatureIntersection.max_temperature):
            self._temperatureIntersection.min_temperature = 0.0
            self._temperatureIntersection.max_temperature = 0.0
            self._temperatureIntersection.is_found = False
            return

        self._temperatureIntersection.is_found = True

    #збереження вибору користувача у файл
    def save_selected(
            self,
            user_name: str
    ) -> bool:
        if not self._selected:
            if g_current_log_language == LogLanguage.Ukrainian:
                raise NoSelectionException(
                    "save_selected: немає вибраних атракціонів для збереження"
                )
            else:
                raise NoSelectionException(
                    "save_selected: no selected attractions to save"
                )

        try:
            return File.save_selected(
                user_name = user_name,
                selected = self._selected
            )
        except MyBaseException as exception:
            log_exception(exception)
            return False

    #загальна вартість вибраних атракціонів
    def selected_total(self) -> float:
        return sum(attraction.get_price() for attraction in self._selected)

    def print_all_selections(self) -> None:
        File.print_all_selections()

    def get_selected_count(self) -> int:
        return len(self._selected)