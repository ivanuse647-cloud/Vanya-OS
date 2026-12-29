#!/usr/bin/env python3

import os
import platform
import random
from datetime import datetime

APP_NAME = "VANYA OS MOBILE EDITION"
VERSION = "1.1"


def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def pause():
    input("\nНажми Enter, чтобы вернуться в меню...")


def show_header():
    print(APP_NAME)
    print(f"Версия {VERSION}")
    print("-" * 50)


def files():
    clear_screen()
    show_header()
    print("📁 ФАЙЛЫ")
    print("-" * 50)
    print("Текущая папка:", os.getcwd())
    print("\nСодержимое:")
    try:
        for item in os.listdir():
            print("  •", item)
    except OSError as error:
        print("Ошибка:", error)
    pause()


def notes():
    clear_screen()
    show_header()
    print("📝 ЗАМЕТКИ")
    print("-" * 50)
    text = input("Напиши заметку: ")

    if text.strip():
        with open("vanya_notes.txt", "a", encoding="utf-8") as file:
            file.write(text.strip() + "\n")
        print("\n✓ Заметка сохранена в vanya_notes.txt")
    else:
        print("\nЗаметка пустая.")
    pause()


def games():
    clear_screen()
    show_header()
    print("🎮 ИГРЫ")
    print("-" * 50)
    print("1 - Камень, ножницы, бумага")
    print("2 - Угадай число")
    print("3 - Назад")

    choice = input("\nВыбери игру: ").strip()

    if choice == "1":
        rock_paper_scissors()
    elif choice == "2":
        guess_number()
    elif choice != "3":
        print("\nНеизвестная игра.")

    if choice != "3":
        pause()


def rock_paper_scissors():
    choices = {"1": "Камень", "2": "Ножницы", "3": "Бумага"}
    wins = {("Камень", "Ножницы"), ("Ножницы", "Бумага"), ("Бумага", "Камень")}

    while True:
        print("\n1 - Камень")
        print("2 - Ножницы")
        print("3 - Бумага")
        print("4 - Назад")
        choice = input("\nТвой выбор: ").strip()

        if choice == "4":
            break
        if choice not in choices:
            print("Выбери число от 1 до 4.")
            continue

        player = choices[choice]
        computer = random.choice(list(choices.values()))
        print(f"\nТы: {player}")
        print(f"Компьютер: {computer}")

        if player == computer:
            print("Ничья!")
        elif (player, computer) in wins:
            print("Ты победил! 🎉")
        else:
            print("Компьютер победил!")


def guess_number():
    number = random.randint(1, 20)
    attempts = 5

    print("\nЯ загадал число от 1 до 20.")
    print(f"У тебя {attempts} попыток.")

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"\nПопытка {attempt}: ").strip())
        except ValueError:
            print("Введите целое число.")
            continue

        if guess == number:
            print(f"Верно! Загаданное число — {number}.")
            return
        if guess < number:
            print("Больше!")
        else:
            print("Меньше!")

    print(f"\nПопытки закончились. Это было число {number}.")


def calculator():
    clear_screen()
    show_header()
    print("🧮 КАЛЬКУЛЯТОР")
    print("-" * 50)
    print("Примеры: 2 + 2, 10 * 5, 20 / 4")
    print("Для выхода напиши: exit")

    while True:
        expression = input("\n>>> ").strip()
        if expression.lower() == "exit":
            break

        allowed = set("0123456789+-*/().% ")
        if not expression or any(char not in allowed for char in expression):
            print("Можно использовать только числа и + - * / % ( ).")
            continue

        try:
            result = eval(expression, {"__builtins__": {}}, {})
            print("=", result)
        except Exception:
            print("Ошибка вычисления.")


def terminal():
    clear_screen()
    show_header()
    print("💻 VANYA TERMINAL")
    print("-" * 50)
    print("Команды выполняются через систему Android/Termux.")
    print("exit — назад в Vanya OS.")

    while True:
        command = input("\nVanya $ ").strip()
        if command.lower() == "exit":
            break
        if command:
            os.system(command)


def settings():
    clear_screen()
    show_header()
    print("⚙️ НАСТРОЙКИ")
    print("-" * 50)
    print("1 - Версия Vanya OS")
    print("2 - Платформа")
    print("3 - Время")
    print("4 - Назад")

    choice = input("\nВыбери пункт: ").strip()

    if choice == "1":
        print(f"\nVanya OS Mobile Edition {VERSION}")
    elif choice == "2":
        print(f"\nПлатформа: {platform.platform()}")
        print(f"Python: {platform.python_version()}")
    elif choice == "3":
        print(f"\nСейчас: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
    elif choice != "4":
        print("\nНеизвестный пункт.")

    if choice != "4":
        pause()


def all_functions():
    clear_screen()
    show_header()
    print("🧰 ВСЕ ФУНКЦИИ")
    print("-" * 50)
    print("1 - Файлы")
    print("2 - Заметки")
    print("3 - Игры")
    print("4 - Калькулятор")
    print("5 - Терминал")
    print("6 - Настройки")
    print("7 - Информация о системе")
    pause()


def system_info():
    clear_screen()
    show_header()
    print("🖥️ ИНФОРМАЦИЯ О СИСТЕМЕ")
    print("-" * 50)
    print(f"ОС: {platform.system()} {platform.release()}")
    print(f"Архитектура: {platform.machine()}")
    print(f"Python: {platform.python_version()}")
    print(f"Папка: {os.getcwd()}")
    print(f"Время: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
    pause()


def store():
    clear_screen()
    show_header()
    print("🛒 VANYA STORE")
    print("-" * 50)
    print("Магазин пока пуст.")
    print("Скоро здесь появятся приложения и моды!")
    pause()


def main():
    while True:
        clear_screen()
        show_header()

        print("1 - Файлы")
        print("2 - Заметки")
        print("3 - Игры")
        print("4 - Калькулятор")
        print("5 - Терминал")
        print("6 - Настройки")
        print("7 - Все функции")
        print("8 - Информация о системе")
        print("9 - Vanya Store")
        print("10 - Выход")

        print("-" * 50)
        choice = input("Выбери название функции: ").strip()

        if choice == "1":
            files()
        elif choice == "2":
            notes()
        elif choice == "3":
            games()
        elif choice == "4":
            calculator()
        elif choice == "5":
            terminal()
        elif choice == "6":
            settings()
        elif choice == "7":
            all_functions()
        elif choice == "8":
            system_info()
        elif choice == "9":
            store()
        elif choice == "10":
            clear_screen()
            print(APP_NAME)
            print("До встречи! 👋")
            break
        else:
            print("\n❌ Такой функции нет.")
            input("Нажми Enter...")


if __name__ == "__main__":
    main()
