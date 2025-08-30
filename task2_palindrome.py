
from __future__ import annotations

from collections import deque
import sys
import re


def normalize(text: str) -> str:
    """Залишає лише буквено-цифрові символи та зводить до нижнього регістру."""
    return re.sub(r"[^0-9a-zA-Zа-яА-ЯёЁіІїЇєЄґҐ]", "", text).lower()


def is_palindrome(text: str) -> bool:
    """Перевіряє, чи є рядок паліндромом, використовуючи двосторонню чергу (deque)."""
    cleaned = normalize(text)
    d = deque(cleaned)
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


def main() -> None:
    if len(sys.argv) > 1:
        # Використати аргументи командного рядка як рядок
        phrase = " ".join(sys.argv[1:])
    else:
        phrase = input("Введіть рядок для перевірки на паліндром: ")
    result = is_palindrome(phrase)
    print(f"→ {result}")


if __name__ == "__main__":
    main()
