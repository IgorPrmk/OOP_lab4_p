# coding: cp1251

#будь яка помилка
class MyBaseException(Exception):
    __slots__ = ["_error_message_"]

    def __init__(
        self, 
        error_message: str
    ) -> None:
        self._error_message_: str = error_message

    #що за помилка
    def __str__(self) -> str:
        return f"MyBaseException: {self._error_message_}"