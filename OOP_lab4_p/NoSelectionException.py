# coding: cp1251

from MyLogicError import MyLogicError

#помилка відсутності вибраних атракціонів
class NoSelectionException(MyLogicError):
    def __str__(self) -> str:
        return f"NoSelectionException: {self._error_message_}"