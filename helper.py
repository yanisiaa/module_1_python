import json
import os
from googletrans import Translator, LANGUAGES
from colorama import init

# ініціалізація кольорів для Windows
init(autoreset=True)

translator = Translator()


def translate_text(text: str, lang: str) -> str:
    lang = lang.strip().lower()

    if lang not in LANGUAGES:
        return text

    if lang == "uk":
        return text

    try:
        result = translator.translate(text, src="uk", dest=lang)
        return result.text
    except Exception:
        return text


def get_language_name(lang: str) -> str:
    names = {
        "uk": "Українська",
        "en": "English"
    }
    return names.get(lang, "Українська")


def save_data(filename: str, x: float, y: float, lang: str) -> None:
    data = {
        "x": x,
        "y": y,
        "lang": lang
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_data(filename: str):
    if not os.path.exists(filename):
        return None

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        x = float(data["x"])
        y = float(data["y"])
        lang = str(data["lang"]).strip().lower()

        return x, y, lang
    except (ValueError, KeyError, TypeError, json.JSONDecodeError):
        return None


def compare_values(x: float, y: float):
    abs_diff_squares = abs(x ** 2 - y ** 2)
    square_difference = (x - y) ** 2
    return abs_diff_squares, square_difference