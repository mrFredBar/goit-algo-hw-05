#number_generator
#повинна приймати рядок як аргумент і повертати генератор, що ітерує по всіх дійсних числах у тексті
import re
from typing import Generator, Callable

def generator_numbers(text: str):
    """
    Приймає рядок text і повертає генератор, що ітерує по всіх дійсних числах у тексті.
    """
    pattern = r"(?<=\s)-?\d+\.\d+(?=\s)"

    for match in re.finditer(pattern, text):
        yield float(match.group())




    #має використовувати генератор generator_numbers для обчислення загальної суми чисел у вхідному рядку та приймати його як аргумент при виклику.

def sum_profit(
    text: str,
    func: Callable[[str], Generator[float, None, None]]
) -> float:
    """
    Використовує генератор func для обчислення загальної суми чисел у рядку text.
    """
    return sum(func(text))





# Приклад використання
text = ("Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів.")
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")

