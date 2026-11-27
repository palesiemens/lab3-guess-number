"""Графическая игра «Угадай число» на Tkinter."""

import tkinter as tk
from tkinter import messagebox, ttk

from game import GuessGame


class GuessNumberApp:
    """Создаёт окно игры и обрабатывает действия."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.game = GuessGame()

        self.root.title("Угадай число")
        self.root.geometry("560x430")
        self.root.minsize(460, 360)
        self.root.resizable(True, True)

        self._create_menu()
        self._create_widgets()
        self._update_attempts()

    def _create_menu(self) -> None:
        """Создаёт меню приложения."""
        menu_bar = tk.Menu(self.root)

        game_menu = tk.Menu(menu_bar, tearoff=0)
        game_menu.add_command(label="Новая игра", command=self.new_game)
        game_menu.add_separator()
        game_menu.add_command(label="Выход", command=self.root.destroy)
        menu_bar.add_cascade(label="Игра", menu=game_menu)

        settings_menu = tk.Menu(menu_bar, tearoff=0)
        settings_menu.add_command(
            label="Размер окна", command=self.open_size_settings
        )
        menu_bar.add_cascade(label="Настройки", menu=settings_menu)

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="Правила", command=self.show_rules)
        help_menu.add_command(label="О программе", command=self.show_about)
        menu_bar.add_cascade(label="Справка", menu=help_menu)

        self.root.config(menu=menu_bar)

    def _create_widgets(self) -> None:
        """Размещает основные элементы окна."""
        frame = ttk.Frame(self.root, padding=28)
        frame.pack(fill="both", expand=True)

        title = ttk.Label(
            frame, text="Угадай число", font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=(14, 8))

        description = ttk.Label(
            frame,
            text=(
                "Я загадал число от 1 до 100. "
                "Попробуй его найти!"
            ),
            wraplength=440,
            justify="center",
        )
        description.pack(pady=(0, 22))

        self.result_label = ttk.Label(
            frame,
            text="Введи число и нажми «Проверить».",
            font=("Segoe UI", 12),
            wraplength=440,
            justify="center",
        )
        self.result_label.pack(pady=12)

        self.guess_entry = ttk.Entry(frame, width=18, justify="center")
        self.guess_entry.pack(pady=8)
        self.guess_entry.bind("<Return>", self.submit_guess)

        self.guess_button = ttk.Button(
            frame, text="Проверить", command=self.submit_guess
        )
        self.guess_button.pack(pady=8)

        self.attempts_label = ttk.Label(frame, text="Попыток: 0")
        self.attempts_label.pack(pady=12)

        new_game_button = ttk.Button(
            frame, text="Новая игра", command=self.new_game
        )
        new_game_button.pack(pady=8)

    def submit_guess(self, event=None) -> None:
        """Проверяет введённое число."""
        value = self.guess_entry.get().strip()
        if not value:
            messagebox.showwarning("Пустой ввод", "Введи число.")
            return

        try:
            guess = int(value)
            result = self.game.make_guess(guess)
        except (ValueError, TypeError) as error:
            messagebox.showwarning("Некорректный ввод", str(error))
            return

        self._update_attempts()
        if result == "higher":
            self.result_label.config(
                text="Загаданное число больше."
            )
        elif result == "lower":
            self.result_label.config(
                text="Загаданное число меньше."
            )
        else:
            self.result_label.config(
                text=(
                    f"Верно! Число: {guess}. "
                    f"Попыток: {self.game.attempts}"
                )
            )
            self.guess_button.config(state="disabled")
            self.guess_entry.config(state="disabled")
            messagebox.showinfo(
                "Победа",
                f"Ты угадал число {guess} за "
                f"{self.game.attempts} попыток!",
            )

        self.guess_entry.delete(0, tk.END)
        if self.guess_button["state"] != "disabled":
            self.guess_entry.focus_set()

    def new_game(self) -> None:
        """Начинает новую игру."""
        self.game.new_game()
        self.result_label.config(text="Новое число загадано.")
        self.guess_entry.config(state="normal")
        self.guess_button.config(state="normal")
        self.guess_entry.delete(0, tk.END)
        self._update_attempts()
        self.guess_entry.focus_set()

    def _update_attempts(self) -> None:
        """Обновляет счётчик попыток."""
        self.attempts_label.config(text=f"Попыток: {self.game.attempts}")

    def open_size_settings(self) -> None:
        """Открывает настройки размера окна."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Размер окна")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()

        frame = ttk.Frame(dialog, padding=18)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Ширина (420–1200):").grid(
            row=0, column=0, sticky="w", pady=6
        )
        width_entry = ttk.Entry(frame, width=12)
        width_entry.insert(0, str(self.root.winfo_width()))
        width_entry.grid(row=0, column=1, padx=8)

        ttk.Label(frame, text="Высота (320–900):").grid(
            row=1, column=0, sticky="w", pady=6
        )
        height_entry = ttk.Entry(frame, width=12)
        height_entry.insert(0, str(self.root.winfo_height()))
        height_entry.grid(row=1, column=1, padx=8)

        def apply_size() -> None:
            try:
                width = int(width_entry.get())
                height = int(height_entry.get())
            except ValueError:
                messagebox.showerror(
                    "Ошибка",
                    "Ширина и высота должны быть целыми числами.",
                    parent=dialog,
                )
                return

            if not 420 <= width <= 1200 or not 320 <= height <= 900:
                messagebox.showerror(
                    "Ошибка",
                    (
                        "Ширина должна быть от 420 до 1200, "
                        "высота — от 320 до 900."
                    ),
                    parent=dialog,
                )
                return

            self.root.geometry(f"{width}x{height}")
            dialog.destroy()

        buttons = ttk.Frame(frame)
        buttons.grid(row=2, column=0, columnspan=2, pady=(14, 0))
        ttk.Button(buttons, text="Применить", command=apply_size).pack(
            side="left", padx=5
        )
        ttk.Button(buttons, text="Отмена", command=dialog.destroy).pack(
            side="left", padx=5
        )
        width_entry.focus_set()

    def show_rules(self) -> None:
        """Показывает правила игры."""
        messagebox.showinfo(
            "Правила игры",
            (
                "Компьютер загадывает число от 1 до 100. "
                "Вводи варианты. Программа сообщает, больше или "
                "меньше загаданное число. Побеждает тот, кто угадает."
            ),
        )

    def show_about(self) -> None:
        """Показывает информацию о программе."""
        messagebox.showinfo(
            "О программе",
            (
                "Игра «Угадай число»\n"
                "Лабораторная работа № 3\nВариант 4"
            ),
        )


def main() -> None:
    """Создаёт окно и запускает цикл событий Tkinter."""
    root = tk.Tk()
    GuessNumberApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
