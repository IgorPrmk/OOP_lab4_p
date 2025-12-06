# coding: cp1251

from enum import Enum
import sys

from FileOpenException import FileOpenException
from MyBaseException import MyBaseException
from SupportingFunctions import int_in_range

#мова логування
class LogLanguage(Enum):
    Ukrainian = 1
    English = 2

#поточна мова логування (за замовчуванням: англійська)
g_current_log_language: LogLanguage = LogLanguage.English

#встановлення мови логування
def set_log_language(language: LogLanguage) -> None:
    global g_current_log_language
    g_current_log_language = language

#глобальний файл для логів (аналог static ofstream)
_g_log_file_ = None

#перенаправлення помилок у файл
def error_to_file(file_path: str) -> None:
    global _g_log_file_

    #якщо файл відкрито
    if _g_log_file_ is not None:
        #то помилки вже перенаправлено у файл
        return

    try:
        #відкриття файлу
        _g_log_file_ = open(
            #шлях до файлу
            file = file_path,
            #режим додавання в кінець файлу
            mode = "a",
            #для української мови
            encoding = "cp1251",
            #заміна некоректних символів на '?'
            errors = "replace")

    except Exception as exception:
        if g_current_log_language == LogLanguage.Ukrainian:
            raise FileOpenException(
                f"error_to_file: не вдалося відкрити файл з помилками '{file_path}'"
            ) from exception
        else:
            raise FileOpenException(
                f"error_to_file: cannot open log file '{file_path}'"
            ) from exception

    #використання того самого буфера, що і файл
    #помилки в файл, а не в консоль
    sys.stderr = _g_log_file_

#виключення з урахуванням мови
def log_exception(exception: MyBaseException) -> None:
    if g_current_log_language == LogLanguage.Ukrainian:
        print("Виняток: " + str(exception), file = sys.stderr)
    else:
        print("Exception: " + str(exception), file = sys.stderr)

#налаштування мови для помилок та куди виводити їх (консоль, файл)
def configure_logging() -> None:
    print("Select log language:")
    print("1) Ukrainian")
    print("2) English")
    language = int_in_range("Your choice: ", 1, 2)

    if language == 1:
        set_log_language(LogLanguage.Ukrainian)
    else:
        set_log_language(LogLanguage.English)

    print()
    print("Where to output errors?")
    print("1) Console")
    print("2) File")

    output = int_in_range("Your choice: ", 1, 2)
    if output == 2:
        error_to_file("errors.txt")