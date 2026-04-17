from datetime import date, timedelta

tasks = [
    {"title": "Купить молоко", "deadline": date(2026, 4, 15)},
    {"title": "Сдать проект", "deadline": date(2026, 4, 17)},
    {"title": "Позвонить маме", "deadline": date(2026, 4, 20)},
    {"title": "Полить цветы", "deadline": date(2026, 4, 25)},
]

def task_planner(task_list):
    today = date.today()
    next_week = today + timedelta(days=7)

    print(f"--- Планировщик задач (Сегодня: {today}) ---")

    print("\nСегодня нужно выполнить:")
    for t in task_list:
        if t["deadline"] == today:
            print(f"- {t['title']}")

    print("\nПросроченные задачи:")
    for t in task_list:
        if t["deadline"] < today:
            print(f"- {t['title']} (было нужно до {t['deadline']})")

    print("\nЗадачи на ближайшие 7 дней:")
    for t in task_list:
        if today <= t["deadline"] <= next_week:
            print(f"- {t['title']} ({t['deadline']})")

task_planner(tasks)