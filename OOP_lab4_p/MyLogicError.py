# coding: cp1251

from MyBaseException import MyBaseException

#логічна помилка: неправильні дії користувача або програми
class MyLogicError(MyBaseException):
    def __str__(self) -> str:
        return f"MyLogicError: {self._error_message_}"