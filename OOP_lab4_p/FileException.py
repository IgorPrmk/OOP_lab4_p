# coding: cp1251

from MyBaseException import MyBaseException

#помилка роботи з файлами
class FileException(MyBaseException):
    def __str__(self) -> str:
        return f"FileException: {self._error_message_}"