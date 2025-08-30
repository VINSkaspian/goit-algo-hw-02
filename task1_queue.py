
from __future__ import annotations

import argparse
import time
from queue import Queue, Empty
from dataclasses import dataclass, field
from typing import Any, Dict, Optional
from datetime import datetime
import itertools
import random


@dataclass
class Request:
    id: int
    created_at: datetime = field(default_factory=datetime.now)
    payload: Dict[str, Any] = field(default_factory=dict)

    def __str__(self) -> str:
        return f"Request(id={self.id}, created_at={self.created_at:%Y-%m-%d %H:%M:%S}, payload={self.payload})"


class ServiceCenter:
    """Імітація сервісного центру, що працює з чергою заявок."""
    def __init__(self) -> None:
        self.queue: Queue[Request] = Queue()
        self._id_counter = itertools.count(1)

    # === Псевдокод: generate_request ===
    def generate_request(self, payload: Optional[Dict[str, Any]] = None) -> Request:
        """Створює нову заявку і додає її до черги."""
        req = Request(id=next(self._id_counter), payload=payload or self._random_payload())
        self.queue.put(req)
        print(f"Додано: {req}")
        return req

    # === Псевдокод: process_request ===
    def process_request(self) -> Optional[Request]:
        """Знімає заявку з черги та 'обробляє' її (імітація)."""
        try:
            req = self.queue.get_nowait()
        except Empty:
            print("Черга пуста — нема чого обробляти.")
            return None

        print(f"Обробка: {req}")
        # тут могла би бути складніша логіка обробки...
        time.sleep(0.05)  # невелика затримка для наочності
        print(f"Готово: id={req.id}\n")
        return req

    def queue_size(self) -> int:
        return self.queue.qsize()

    def _random_payload(self) -> Dict[str, Any]:
        return {
            "customer": random.choice(["Alice", "Bob", "Carol", "Dmitri", "Eva"]),
            "issue": random.choice(["password reset", "broken screen", "battery", "update", "delivery"]),
            "priority": random.choice(["low", "medium", "high"]),
        }

    # === Головний цикл симуляції ===
    def run_simulation(
        self,
        cycles: int = 10,
        new_min: int = 0,
        new_max: int = 2,
        process_per_cycle: int = 1,
        delay: float = 0.0,
    ) -> None:
        """Імітує роботу сервісного центру протягом N циклів.

        На кожному циклі:
        - автоматично генеруємо випадкову кількість нових заявок (new_min..new_max);
        - обробляємо process_per_cycle заявок послідовно (FIFO).
        """
        for step in range(1, cycles + 1):
            print(f"=== Цикл {step}/{cycles} ===")
            to_add = random.randint(new_min, new_max)
            for _ in range(to_add):
                self.generate_request()
            for _ in range(process_per_cycle):
                self.process_request()
            if delay > 0:
                time.sleep(delay)
        # наприкінці можемо догризти все, що залишилося (опційно)
        while not self.queue.empty():
            self.process_request()


def main() -> None:
    parser = argparse.ArgumentParser(description="Імітація сервісного центру (Queue)")
    parser.add_argument("--cycles", type=int, default=8, help="Кількість циклів симуляції (default: 8)")
    parser.add_argument("--new-min", type=int, default=0, help="Мін. нових заявок за цикл (default: 0)")
    parser.add_argument("--new-max", type=int, default=2, help="Макс. нових заявок за цикл (default: 2)")
    parser.add_argument("--process-per-cycle", type=int, default=1, help="Скільки обробляти за цикл (default: 1)")
    parser.add_argument("--delay", type=float, default=0.0, help="Затримка між циклами у секундах (default: 0)")
    parser.add_argument("--cli", action="store_true", help="Запустити просте меню замість авто-симуляції")


    args = parser.parse_args()
    sc = ServiceCenter()

    if args.cli:
        # Просте меню
        actions = {
            "1": "Створити N нових заявок",
            "2": "Обробити 1 заявку",
            "3": "Обробити всі заявки",
            "4": "Показати розмір черги",
            "0": "Вихід",
        }
        while True:
            print("\nМеню:")
            for k, v in actions.items():
                print(f"  {k}. {v}")
            choice = input("Ваш вибір: ").strip()
            if choice == "1":
                try:
                    n = int(input("Скільки створити заявок?: ").strip())
                except ValueError:
                    print("Введіть ціле число.")
                    continue
                for _ in range(max(0, n)):
                    sc.generate_request()
            elif choice == "2":
                sc.process_request()
            elif choice == "3":
                while sc.queue_size() > 0:
                    sc.process_request()
            elif choice == "4":
                print(f"У черзі: {sc.queue_size()} заявок.")
            elif choice == "0":
                break
            else:
                print("Невідомий вибір. Спробуйте ще."
                )
    else:
        # Автоматична симуляція
        sc.run_simulation(
            cycles=args.cycles,
            new_min=args.new_min,
            new_max=args.new_max,
            process_per_cycle=args.process_per_cycle,
            delay=args.delay,
        )


if __name__ == "__main__":
    main()
