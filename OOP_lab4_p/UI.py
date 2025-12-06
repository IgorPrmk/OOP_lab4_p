# coding: cp1251

from Attraction import Attraction
from IndoorAttraction import IndoorAttraction
from OutdoorAttraction import OutdoorAttraction
from File import File
from SupportingFunctions import int_in_range, input_correct_string, input_correct_double
from NoSelectionException import NoSelectionException
from Logging import log_exception
from MyBaseException import MyBaseException

#для роботи з інтерфейсом (статичний клас)
class UI:

    #виведення списку атракціонів
    @staticmethod
    def print_attractions(attractions: list[Attraction]) -> None:
        print()
        print("-----------------------------------------")

        for index, currentAttraction in enumerate(
                iterable = attractions,
                start = 1
        ):
            print(f"N{index} {currentAttraction.print()}")

        print("-----------------------------------------")

    #створення актракціону відповідного типу
    @staticmethod
    def create_appropriate_attraction_type() -> Attraction:
        print()
        print("Select the type of attraction:")
        print("1) Indoor attraction")
        print("2) Outdoor attraction with a temperature range")

        attraction_type: int = int_in_range(
            text = "Your choice (1 or 2): ",
            min_value = 1,
            max_value = 2
        )

        name: str = input_correct_string(text = "Name: ")
        price: float = input_correct_double(text = "Price ($): ")

        #створення відповідного атракціону
        if attraction_type == 1:
            return IndoorAttraction(
                name = name,
                price = price
            )
        else:
            print("Enter the allowable temperature range (C).")
            min_temperature: float = input_correct_double(
                text = "Enter the minimum allowable temperature: ",
                positive = False
            )
            max_temperature: float = input_correct_double(
                text = "Enter the maximum allowable temperature: ",
                positive = False
            )

            return OutdoorAttraction(
                name = name,
                price = price,
                min_temperature = min_temperature,
                max_temperature = max_temperature
            )

    #команди інтерфейсу
    @staticmethod
    def _command_handler(command: int, park: "Park") -> None:
        if command == 1:
            #вивести список доступних атракціонів
            park.print_available()

        elif command == 2:
            #створення та додавання нового атракціону до списку доступних атракціонів
            attraction: Attraction = UI.create_appropriate_attraction_type()
            park.add_available(attraction = attraction)
            print("The attraction has been added.")

        elif command == 3:
            #спроба зберегти список доступних атракціонів у файл
            if park.save_available():
                print("The updated list of available attractions has been saved.")
            else:
                print("Error! The updated list of available attractions hasn't been saved!")

        elif command == 4:
            #якщо список доступних атракціонів порожній
            if park.get_available_count() == 0:
                print("The list of available attractions is empty.")
                return

            #інакше вивести список доступних атракціонів
            park.print_available()

            print("Enter numbers to add attractions to your list of selected attractions. 0 to finish adding.")

            #додавання атракціонів до списку вибраних атракціонів за номером
            while True:
                attraction_n: int = int_in_range(
                    text = "N: ",
                    min_value = 0,
                    max_value = park.get_available_count()
                )

                if attraction_n == 0:
                    break

                if park.select(attraction_n = attraction_n):
                    print("Has been added to the list of selected attractions.")
                else:
                    print("Attraction number is incorrect.")

        elif command == 5:
            #вивести список вибраних атракціонів
            park.print_selected()

        elif command == 6:
            #обчислення спільної допустимої температури для вибраних Outdoor атракціонів
            park.common_outdoor_temperature()

            #якщо обчислити не вдалося
            if not park.get_temperature_intersection().is_found:
                print("No outdoor attractions selected or no common interval.")
            #якщо обчислити вдалося
            else:
                print(f"Common allowable temperature: {park.get_temperature_intersection().min_temperature} .. {park.get_temperature_intersection().max_temperature} C")

        elif command == 7:
            #ім'я користувача
            user_name: str = input_correct_string(text = "Enter your username: ")

            try:
                #спроба зберегти вибір користувача у файл
                if park.save_selected(user_name = user_name):
                    print(f"The selection is saved in the file 'selections/{File.correct_file_name(name = user_name)}.txt'.")
                else:
                    print("Failed to save selection!")
            except NoSelectionException as exception:
                log_exception(exception)
                print("No selected attractions to save.")
            except MyBaseException as exception:
                log_exception(exception)
                print("Failed to save selection!")

        elif command == 8:
            #вивести всі вибори всіх попередніх користувачів
            park.print_all_selections()

        elif command == 9:
            #очищення списку доступних атракціонів
            if park.clear_available():
                print("Available attractions cleared.")
            else:
                print("Failed to clear file with available attractions.")

        elif command == 10:
            #якщо список доступних атракціонів порожній
            if park.get_available_count() == 0:
                print("The list of available attractions is empty.")
                return

            park.print_available()

            attraction_n: int = int_in_range(
                text = "Enter the number to delete: ",
                min_value = 1,
                max_value = park.get_available_count()
            )

            if park.remove_available(attraction_n = attraction_n):
                print("The available attraction has been deleted.")
            else:
                print("Failed to delete the available attraction.")

        elif command == 11:
            park.print_selected()

            #якщо список доступних атракціонів порожній
            if park.get_selected_count() == 0:
                print("No selected attractions.")
                return

            #який атракціон скасувати
            attraction_n: int = int_in_range(
                text = "Enter the selected number to remove: ",
                min_value = 1,
                max_value = park.get_selected_count()
            )

            #скасувати вибраний атракціон
            if park.remove_selected(attraction_n = attraction_n):
                print("The selected attraction has been removed.")
            else:
                print("Incorrect number of selected attraction.")

        elif command == 12:
            #скасувати всі вибрані атракціони
            park.clear_selected()
            print("All selected attractions have been cleared.")

        elif command == 13:
            print(f"Total price of selected attractions: ${park.selected_total()}")

    #показати меню
    @staticmethod
    def _show_menu() -> None:
        print()
        print("Attraction park")
        print("1) Show available attractions")
        print("2) Add attraction to available attractions")
        print("3) Save available attractions to a file")
        print("4) Select attractions (add to selected)")
        print("5) Show selected attractions")
        print("6) Calculate the common allowable temperature for selected outdoor attractions")
        print("7) Save your selection to a file")
        print("8) View all saved selections (who selected what)")
        print("9) Clear available attractions")
        print("10) Delete a specific available attraction")
        print("11) Remove a specific selected attraction")
        print("12) Clear all selected attractions")
        print("13) Show total price of selected attractions")
        print("0) Exit")

    #запуск інтерфейсу
    @staticmethod
    def run(park: "Park") -> None:

        #спроба завантажити список доступних атракціонів з файлу "available_attractions.txt"
        if park.load_available_attraction():
            print("The list of available attractions has been loaded from the file.")
        else:
            print("No file with a list of available attractions was found. You need to create a new list.")
            attraction_number: int = int_in_range(
                text = "How many attractions should be added? (0..1000): ",
                min_value = 0,
                max_value = 1000
            )
            for index in range(attraction_number):
                print()
                print(f"Attraction N{index + 1}:")
                park.add_available(attraction = UI.create_appropriate_attraction_type())
            if park.save_available():
                print("The list is saved in 'available_attractions.txt'.")
            else:
                print("Error saving the list of available attractions!")

        while True:
            #показати меню
            UI._show_menu()

            #отримання команди від користувача
            command: int = int_in_range(
                text = "Your choice: ",
                min_value = 0,
                max_value = 13
            )

            if command == 0:
                print("See you later!")
                return

            #обробка команд
            UI._command_handler(
                command = command,
                park = park
            )