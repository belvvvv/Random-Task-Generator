import tkinter as tk
from tkinter import messagebox
import random
import json
import os

# ---------------------- Данные ---------------------- #

TASKS_FILE = "tasks_history.json"

tasks = [
    {"task": "Прочитать статью", "category": "Учёба"},
    {"task": "Сделать зарядку", "category": "Спорт"},
    {"task": "Написать отчёт", "category": "Работа"},
    {"task": "Повторить Python", "category": "Учёба"},
    {"task": "Пробежка 15 минут", "category": "Спорт"},
]

history = []

# ---------------------- Функции ---------------------- #

def generate_task():
    category = category_var.get()

    filtered_tasks = [
        task for task in tasks
        if category == "Все" or task["category"] == category
    ]

    if not filtered_tasks:
        messagebox.showwarning("Нет задач", "Для выбранной категории задач нет.")
        return

    selected_task = random.choice(filtered_tasks)

    result_label.config(
        text=f"{selected_task['task']} ({selected_task['category']})"
    )

    history.append(selected_task)

    update_history()
    save_history()


def update_history():
    history_listbox.delete(0, tk.END)

    for item in history:
        history_listbox.insert(
            tk.END,
            f"{item['task']} ({item['category']})"
        )


def add_task():
    task_text = task_entry.get().strip()
    category = new_category_var.get()

    if not task_text:
        messagebox.showerror(
            "Ошибка",
            "Название задачи не может быть пустым!"
        )
        return

    tasks.append({
        "task": task_text,
        "category": category
    })

    task_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Успех",
        "Новая задача добавлена!"
    )


def save_history():
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


def load_history():
    global history

    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        update_history()

# ---------------------- GUI ---------------------- #

root = tk.Tk()
root.title("Random Task Generator")
root.geometry("500x500")
root.resizable(False, False)

# ---------------------- Заголовок ---------------------- #

title_label = tk.Label(
    root,
    text="Генератор случайных задач",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

# ---------------------- Фильтр ---------------------- #

category_var = tk.StringVar(value="Все")

tk.Label(root, text="Выберите категорию:").pack()

category_menu = tk.OptionMenu(
    root,
    category_var,
    "Все",
    "Учёба",
    "Спорт",
    "Работа"
)
category_menu.pack(pady=5)

# ---------------------- Кнопка генерации ---------------------- #

generate_button = tk.Button(
    root,
    text="Сгенерировать задачу",
    font=("Arial", 12),
    command=generate_task
)
generate_button.pack(pady=10)

# ---------------------- Результат ---------------------- #

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    fg="blue"
)
result_label.pack(pady=10)

# ---------------------- История ---------------------- #

tk.Label(root, text="История задач:").pack()

history_listbox = tk.Listbox(
    root,
    width=50,
    height=10
)
history_listbox.pack(pady=5)

# ---------------------- Добавление задач ---------------------- #

tk.Label(root, text="Добавить новую задачу").pack(pady=10)

task_entry = tk.Entry(root, width=40)
task_entry.pack()

new_category_var = tk.StringVar(value="Учёба")

new_category_menu = tk.OptionMenu(
    root,
    new_category_var,
    "Учёба",
    "Спорт",
    "Работа"
)
new_category_menu.pack(pady=5)

add_button = tk.Button(
    root,
    text="Добавить задачу",
    command=add_task
)
add_button.pack(pady=5)

# ---------------------- Загрузка истории ---------------------- #

load_history()

# ---------------------- Запуск ---------------------- #

root.mainloop()
