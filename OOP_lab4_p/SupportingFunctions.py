# coding: cp1251

#перевірка введенного цілого числа у вказаному діапазоні [min_value, max_value]
def int_in_range(
        text: str,
        min_value: int,
        max_value: int
) -> int:
    while True:
        #повторення тексту запиту + ввід користувача
        user_input: str = input(text)

        try:
            #перетворення вводу в ціле число + очищення від пробілів
            number: int = int(user_input.strip())
        except Exception:
            print(f"Input error! Enter a number between [{min_value}, {max_value}].")
            continue

        #перевірка чи число в діапазоні
        if not (min_value <= number <= max_value):
            print(f"Input error! Enter a number between [{min_value}, {max_value}].")
            continue

        return number

#ввід дробового числа з не більше 2 десятковими
def input_correct_double(
        text: str,
        positive: bool = True
) -> float:
    while True:
        #повторення тексту запиту + ввід користувача + очищення від пробілів
        user_input: str = input(text).strip()

        #якщо рядок порожній
        if user_input == "":
            #то повторне введення
            continue

        #чи вдається засунути в float
        try:
            value: float = float(user_input)
        except Exception:
            print("Input error. Please enter a number.")
            continue

        #якщо потрібне невід’ємне число
        if positive and value < 0.0:
            print("Input error. Enter a non-negative number.")
            #то повторне введення
            continue

        #чи присутня крапка у введеному
        if "." in user_input:
            #1. розділення на до та після крапки
            #2. взяття другої частини (після крапки)
            #3. видалення зайвих нулів
            part_after_point: str = user_input.split(sep = ".")[1].rstrip("0")

            #якщо кількість знаків після крапки більша за 2
            if len(part_after_point) > 2:
                print("You can only enter up to two decimal places.")
                #то повторне введення
                continue

        return value

#введення та перевірка введеного рядка
def input_correct_string(text: str) -> str:
    while True:
        try:
            user_input: str = input(text).strip()
        except Exception:
            continue

        #якщо рядок не порожній
        if user_input != "":
            return user_input