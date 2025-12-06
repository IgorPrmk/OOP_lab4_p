# coding: cp1251

from typing import Optional
import os
from Attraction import Attraction
from IndoorAttraction import IndoorAttraction
from OutdoorAttraction import OutdoorAttraction
from Logging import LogLanguage, g_current_log_language
from FileOpenException import FileOpenException


#для роботи з файлами (статичний клас)
class File:

    #створення атракціону відповідного типу на основі рядка
    @staticmethod
    def _read_attraction_type(line: str) -> Optional[Attraction]:
        #========================== як виглядають сегменти рядка
        #Indoor   |   Name    |   Price   |
        #Outdoor  |   Name    |   Price   |   min_temperature  |   max_temperature  |
        #=======================================================

        #розділення рядка по '|' та очищення від пробілів
        divided_line: list[str] = [p.strip() for p in line.strip().split("|")]

        #якщо рядок порожній
        if not divided_line:
            return None

        #отримання типу атракціону (перший сегмент рядка: Indoor/Outdoor)
        attraction_type: str = divided_line[0]

        #спроба створення атракціону відповідного типу
        try:
            #якщо тип атракціону Indoor
            if attraction_type == "Indoor":

                #перевірка наявності необхідної кількості сегментів
                #Тип, Назва, Ціна - 3 сегменти
                if len(divided_line) < 3:
                    return None

                #отримання назви та ціни атракціону
                name: str = divided_line[1]
                price: float = float(divided_line[2])

                #створення атракціону Indoor
                return IndoorAttraction(
                    name = name,
                    price = price
                )

            #якщо тип атракціону Outdoor
            elif attraction_type == "Outdoor":

                #перевірка наявності необхідної кількості сегментів
                #Тип, Назва, Ціна, Мін темп., Макс темп. - 5 сегментів
                if len(divided_line) < 5:
                    return None

                #отримання назви, ціни, мінімальної та максимальної температур
                name: str = divided_line[1]
                price: float = float(divided_line[2])
                min_temperature: float = float(divided_line[3])
                max_temperature: float = float(divided_line[4])

                #створення атракціону Outdoor
                return OutdoorAttraction(
                    name = name,
                    price = price,
                    min_temperature = min_temperature,
                    max_temperature = max_temperature
                )

            #якщо невідомий тип атракціону
            else:
                return None

        #якщо float викинув виключення про неправильний формат числа
        except Exception:
            return None

    #завантаження списку доступних атракціонів
    @staticmethod
    def load_available_attraction(
            #шлях до файлу з атракціонами
            file_path: str,
            #куди зберігати завантажені атракціони
            downloaded_attractions: list[Attraction]
    ) -> bool:

        try:
            #файл закриється автоматично після виходу з блоку with
            with open(
                    #шлях до файлу
                    file = file_path,
                    #режим читання
                    mode = 'r'
            ) as file:
                # очищення вектора перед завантаженням
                downloaded_attractions.clear()

                # построкове читання файлу
                for line in file:
                    # очищення рядка від пробілів та \n
                    current_line: str = line.strip()

                    # пропуск порожніх рядків
                    if not current_line:
                        continue

                    # створення атракціону відповідного типу на основі рядка
                    current_attraction: Attraction | None = File._read_attraction_type(line=current_line)

                    # якщо атракціон було успішно створено
                    if current_attraction is not None:
                        # то додаємо його до списку завантажених атракціонів
                        downloaded_attractions.append(current_attraction)
                return True

        except Exception:
            return False

    #збереження списку доступних атракціонів
    @staticmethod
    def save_available(
            #куди зберігати
            file_path: str,
            #які атракціони зберігати
            attractions: list[Attraction]
    ) -> bool:

        try:
            #файл закриється автоматично після виходу з блоку with
            with open(
                    #шлях до файлу
                    file = file_path,
                    #режим запису
                    mode = 'w',
                    #для української мови
                    encoding = "cp1251",
                    #заміна некоректних символів на '?'
                    errors = "replace"
            ) as file:
                # построковий запис атракціонів у файл
                for current_attraction in attractions:
                    # правильний запис атракціону у файл відповідно до типу
                    file.write(current_attraction.write_attraction_type() + '\n')
                return True

        except Exception as exception:
            if g_current_log_language == LogLanguage.Ukrainian:
                raise FileOpenException(
                    f"save_available: не вдалося відкрити файл '{file_path}' для запису"
                ) from exception
            else:
                raise FileOpenException(
                    f"save_available: cannot open file '{file_path}' for writing"
                ) from exception
            return False


    @staticmethod
    def clear_available(file_path: str) -> bool:
        try:
            #файл закриється автоматично після виходу з блоку with
            with open(
                    #шлях до файлу
                    file = file_path,
                    #режим запису
                    mode = 'w',
                    #для української мови
                    encoding = "cp1251",
                    #заміна некоректних символів на '?'
                    errors = "replace"
            ) as file:
                pass
                return True

        except Exception as exception:
            if g_current_log_language == LogLanguage.Ukrainian:
                raise FileOpenException(
                    f"clear_available: не вдалося відкрити файл '{file_path}' для очищення"
                ) from exception
            else:
                raise FileOpenException(
                    f"clear_available: cannot open file '{file_path}' for truncating"
                ) from exception
            return False


    #отримання безпечного імені файлу на основі імені користувача
    @staticmethod
    def correct_file_name(name: str) -> str:
        #якщо ім'я порожнє
        if not name:
            return "user"

        #заміна заборонених символів на '_'
        bad: list[str] = list('/\\:*?"<>|')
        return "".join(('_' if char in bad else char) for char in name)

    #збереження вибору користувача у файл
    @staticmethod
    def save_selected(
            user_name: str,
            selected: list[Attraction]
    ) -> bool:

        #спроба зберегти у папку selections
        try:
            os.makedirs(
                #назва папки
                name = "selections",
                #не викидати виключення, якщо папка вже існує
                exist_ok = True
            )

            #коректне ім'я файлу на основі імені користувача
            correct_name: str = File.correct_file_name(name = user_name)
            file_path: str = os.path.join("selections", f"{correct_name}.txt")

            #підрахунок загальної вартості вибраних атракціонів
            total: float = sum(attraction.get_price() for attraction in selected)

            #файл закриється автоматично після виходу з блоку with
            with open(
                #шлях до файлу
                file = file_path,
                #режим додавання в кінець файлу
                mode = 'a'
            ) as file:
                #запис імені користувача
                file.write(f"{user_name}\n")

                # запис вибраних атракціонів
                for attraction in selected:
                    # правильний запис атракціону у файл відповідно до типу
                    file.write(attraction.write_attraction_type() + "\n")

                # запис загальної вартості
                file.write(f"Total: ${total:g}\n")

                return True

        except Exception as exception:
            if g_current_log_language == LogLanguage.Ukrainian:
                raise FileOpenException(
                    f"save_selected: не вдалося відкрити файл '{file_path}' для запису"
                ) from exception
            else:
                raise FileOpenException(
                    f"save_selected: cannot open file '{file_path}' for writing"
                ) from exception
            return False



    #вивести всі вибори всіх попередніх користувачів
    #хто і що обрав
    @staticmethod
    def print_all_selections() -> None:

        #створення папки selections
        os.makedirs(
            #назва папки
            name = "selections",
            #не викидати виключення, якщо папка вже існує
            exist_ok = True
        )

        with os.scandir("selections") as folder:
            # прохід по всіх файлах у папці selections
            for currentFileInside in folder:
                #якщо це не звичайний файл
                if not currentFileInside.is_file():
                    #то пропускаємо
                    continue

                print()
                #ім'я файлу
                print(currentFileInside.name)

                try:
                    #файл закриється автоматично після виходу з блоку with
                    with open(
                            #шлях до файлу
                            file = currentFileInside.path,
                            #режим читання
                            mode = 'r'
                    ) as file:
                        for line in file:
                            print(line.strip())
                except Exception:
                    print("Failed to read file.")