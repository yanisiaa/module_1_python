from termcolor import cprint
from helper import (
    translate_text,
    save_data,
    load_data,
    compare_values,
    get_language_name
)

FILENAME = "MyData.json"


def main():
    data = load_data(FILENAME)

    # якщо файлу нема або дані некоректні
    if data is None:
        try:
            x, y = map(float, input("Введіть два числа x, y: ").split())
            lang = input("Введіть мову інтерфейсу: ").strip().lower()

            save_data(FILENAME, x, y, lang)
            print(f"Дані збережено в файл {FILENAME}")
        except ValueError:
            print("Помилка: потрібно ввести два числа.")
        return

    x, y, lang = data

    if lang not in ["uk", "en"]:
        lang = "uk"

    abs_diff_squares, square_difference = compare_values(x, y)

    print(translate_text(f"Мова: {get_language_name(lang)}", lang))

    # Два числа
    print(translate_text("Два числа x, y:", lang), end=" ")
    cprint(f"{x:g}", "cyan", end=" ")
    cprint(f"{y:g}", "cyan")

    print()

    # Модуль різності квадратів
    print(translate_text("Модуль різності квадратів:", lang), end=" ")
    print("|", end="")
    cprint(f"{x:g}", "cyan", end="")
    print("^2-", end="")
    cprint(f"{y:g}", "cyan", end="")
    print("^2| =", end=" ")
    cprint(f"{abs_diff_squares:g}", "red", attrs=["bold"])

    # Квадрат різності
    print(translate_text("Квадрат різності:", lang), end=" ")
    print("(", end="")
    cprint(f"{x:g}", "cyan", end="")
    print("-", end="")
    cprint(f"{y:g}", "cyan", end="")
    print(")^2 =", end=" ")
    cprint(f"{square_difference:g}", "red", attrs=["bold"])

    # результат
    if abs_diff_squares > square_difference:
        print(translate_text("Модуль різності більше!", lang))
    elif square_difference > abs_diff_squares:
        print(translate_text("Квадрат різності більше!", lang))
    else:
        print(translate_text("Значення рівні!", lang))


if __name__ == "__main__":
    main()