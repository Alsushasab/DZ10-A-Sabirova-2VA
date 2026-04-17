from datetime import date, datetime

def age_calculator():
    birth_input = input("Введите дату рождения (ДД.ММ.ГГГГ): ")
    
    birth_date = datetime.strptime(birth_input, "%d.%m.%Y").date()
    today = date.today()

    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    print(f"Возраст: {years} лет, {months} мес., {days} дн.")

    next_birthday = date(today.year, birth_date.month, birth_date.day)
    
    # Если в этом году ДР уже прошел, берем следующий год
    if next_birthday <= today:
        next_birthday = date(today.year + 1, birth_date.month, birth_date.day)
    
    delta = next_birthday - today
    print(f"До следующего дня рождения осталось: {delta.days} дней")

age_calculator()