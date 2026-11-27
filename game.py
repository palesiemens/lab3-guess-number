"""Логика игры «Угадай число»."""

import random


class GuessGame:
    """Хранит число и проверяет попытки игрока."""

    def __init__(self, minimum: int = 1, maximum: int = 100) -> None:
        if minimum >= maximum:
            raise ValueError("Верхняя граница должна быть больше нижней.")
        self.minimum = minimum
        self.maximum = maximum
        self.secret_number = 0
        self.attempts = 0
        self.finished = False
        self.new_game()

    def new_game(self) -> None:
        """Начинает игру и выбирает число."""
        self.secret_number = random.randint(self.minimum, self.maximum)
        self.attempts = 0
        self.finished = False

    def make_guess(self, guess: int) -> str:
        """Проверяет число и возвращает результат."""
        if not isinstance(guess, int) or isinstance(guess, bool):
            raise TypeError("Нужно ввести целое число")
        if not self.minimum <= guess <= self.maximum:
            raise ValueError(
                f"Введите число от {self.minimum} до {self.maximum}"
            )
        if self.finished:
            raise ValueError("Игра завершена. Начните новую.")

        self.attempts += 1
        if guess < self.secret_number:
            return "higher"
        if guess > self.secret_number:
            return "lower"

        self.finished = True
        return "correct"
