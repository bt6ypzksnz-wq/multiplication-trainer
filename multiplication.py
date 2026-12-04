import tkinter as tk
import random


class MultiplicationTrainer:
    def __init__(self, root):
        self.root = root
        self.root.title("Таблица умножения")
        self.root.geometry("520x400")
        self.root.configure(bg="#2b2b2b")
        self.root.resizable(False, False)

        self.a = 0
        self.b = 0
        self.locked = False
        self.correct_count = 0   # правильных
        self.total_count = 0     # всего попыток

        # Пример
        self.example_label = tk.Label(
            root, text="", font=("Helvetica", 48, "bold"),
            bg="#2b2b2b", fg="#ffffff"
        )
        self.example_label.pack(pady=25)

        # Поле ввода
        self.entry = tk.Entry(
            root, font=("Helvetica", 28), justify="center", width=10,
            bg="#3c3f41", fg="#ffffff", insertbackground="#ffffff", relief="flat"
        )
        self.entry.pack(pady=10, ipady=8)
        self.entry.bind("<Return>", self.check_answer)
        self.entry.focus_set()

        # Сообщение
        self.message_label = tk.Label(
            root, text="", font=("Helvetica", 18, "bold"),
            bg="#2b2b2b", fg="#4caf50"
        )
        self.message_label.pack(pady=12)

        # Статистика
        self.stats_label = tk.Label(
            root, text="Правильных: 0 из 0 (0%)",
            font=("Helvetica", 16), bg="#2b2b2b", fg="#cccccc"
        )
        self.stats_label.pack(side="bottom", pady=15)

        self.new_example()

    def update_stats(self):
        percent = (self.correct_count / self.total_count * 100) if self.total_count else 0
        self.stats_label.config(
            text=f"Правильных: {self.correct_count} из {self.total_count} "
                 f"({percent:.1f}%)"
        )

    def new_example(self):
        self.a = random.randint(2, 9)
        self.b = random.randint(2, 9)
        self.example_label.config(text=f"{self.a} × {self.b} = ?")
        self.entry.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.locked = False
        # Сразу очищаем сообщение при новом примере
        self.message_label.config(text="")

    def check_answer(self, event=None):
        if self.locked:
            return
        text = self.entry.get().strip()
        if not text:
            return
        try:
            answer = int(text)
        except ValueError:
            self.message_label.config(text="Введи число!", fg="#ff9800")
            return

        correct = self.a * self.b
        self.total_count += 1

        if answer == correct:
            # Правильно — сразу новый пример, без задержки
            self.correct_count += 1
            self.update_stats()
            self.new_example()
        else:
            # Неправильно — показываем ответ и ждём 3 секунды
            self.message_label.config(
                text=f"✘ Неправильно. Правильный ответ: {correct}",
                fg="#f44336"
            )
            self.update_stats()
            self.locked = True
            self.entry.config(state="disabled")
            self.root.after(3000, self.new_example)


if __name__ == "__main__":
    root = tk.Tk()
    app = MultiplicationTrainer(root)
    root.mainloop()