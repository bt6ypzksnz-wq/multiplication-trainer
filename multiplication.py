import tkinter as tk
import random

class MultiplicationTrainer:
    def __init__(self, root):
        self.root = root
        self.root.title("Таблица умножения")
        
        # Делаем окно на весь экран
        self.root.attributes('-fullscreen', True)
        # Меняем цвет фона на темный, чтобы глаза не уставали
        self.root.configure(bg="#2b2b2b")
        
        # Убираем возможность свернуть (по желанию, чтобы совсем не отвлекались)
        self.root.resizable(False, False)

        self.a = 0
        self.b = 0
        self.locked = False
        self.correct_count = 0
        self.total_count = 0

        # Создаем центральный контейнер (Frame), чтобы всё было ровно посередине
        self.main_frame = tk.Frame(root, bg="#2b2b2b")
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Определяем размер экрана для масштабирования шрифтов
        screen_width = root.winfo_screenwidth()
        
        # Пример (очень крупный шрифт)
        self.example_label = tk.Label(
            self.main_frame, text="", font=("Helvetica", int(screen_width/10), "bold"),
            bg="#2b2b2b", fg="#ffffff"
        )
        self.example_label.pack(pady=40)

        # Поле ввода (тоже крупное)
        self.entry = tk.Entry(
            self.main_frame, font=("Helvetica", int(screen_width/15)), 
            justify="center", width=8,
            bg="#3c3f41", fg="#ffffff", insertbackground="#ffffff", relief="flat"
        )
        self.entry.pack(pady=20, ipady=15)
        self.entry.bind("<Return>", self.check_answer)
        self.entry.focus_set()

        # Сообщение (правильно/неправильно)
        self.message_label = tk.Label(
            self.main_frame, text="", font=("Helvetica", int(screen_width/25), "bold"),
            bg="#2b2b2b", fg="#4caf50"
        )
        self.message_label.pack(pady=30)

        # Статистика
        self.stats_label = tk.Label(
            self.main_frame, text="Правильных: 0 из 0 (0%)",
            font=("Helvetica", int(screen_width/35)), bg="#2b2b2b", fg="#cccccc"
        )
        self.stats_label.pack(pady=20)
        
        # Подсказка внизу экрана, как выйти
        self.exit_label = tk.Label(
            root, text="Нажмите ESC, чтобы выйти", 
            font=("Helvetica", 12), bg="#2b2b2b", fg="#666666"
        )
        self.exit_label.pack(side="bottom", pady=10)

        # Привязываем клавишу Esc для выхода из полноэкранного режима
        self.root.bind("<Escape>", self.exit_fullscreen)

        self.new_example()

    def exit_fullscreen(self, event=None):
        # Возвращает окно в обычный режим (на случай, если нужно закрыть)
        self.root.attributes('-fullscreen', False)

    def update_stats(self):
        percent = (self.correct_count / self.total_count * 100) if self.total_count else 0
        self.stats_label.config(
            text=f"Правильных: {self.correct_count} из {self.total_count} ({percent:.1f}%)"
        )

    def new_example(self):
        self.a = random.randint(2, 9)
        self.b = random.randint(2, 9)
        self.example_label.config(text=f"{self.a} × {self.b} = ?")
        self.entry.config(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.locked = False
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
            self.correct_count += 1
            self.update_stats()
            self.new_example()
        else:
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
