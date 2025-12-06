# coding: cp1251

from FileException import FileException

#помилка відкриття файлу
class FileOpenException(FileException):
    def __str__(self) -> str:
        return f"FileOpenException: {self._error_message_}"