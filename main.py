
from __future__ import annotations

import subprocess
import sys
import shlex

MENU = """
=== GOIT HW-02: Основні структури даних ===
1) Запустити Завдання 1 (авто-симуляція)
2) Запустити Завдання 1 (CLI меню)
3) Перевірити паліндром (Завдання 2)
0) Вихід
Ваш вибір: """

def run(cmd: str) -> int:
    return subprocess.call(shlex.split(cmd))

def main() -> None:
    while True:
        choice = input(MENU).strip()
        if choice == "1":
            # Авто-симуляція з типовими параметрами
            run(f"{sys.executable} task1_queue.py --cycles 5 --new-min 1 --new-max 2 --process-per-cycle 1")
        elif choice == "2":
            run(f"{sys.executable} task1_queue.py --cli")
        elif choice == "3":
            text = input("Введіть рядок: ")
            run(f"{sys.executable} task2_palindrome.py {shlex.quote(text)}")
        elif choice == "0":
            print("Бувай!");
            break
        else:
            print("Невірний вибір, спробуйте ще.")

if __name__ == "__main__":
    main()
