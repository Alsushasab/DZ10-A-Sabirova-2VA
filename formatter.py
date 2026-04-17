from datetime import date

def format_date_custom(d):
    months_ru = {
        1: "января", 2: "февраля", 3: "марта", 4: "апреля", 5: "мая", 6: "июня",
        7: "июля", 8: "августа", 9: "сентября", 10: "октября", 11: "ноября", 12: "декабря"
    }
    
    # 1. "10 апреля 2026 года"
    f1 = f"{d.day} {months_ru[d.month]} {d.year} года"
    
    # 2. "10.04.2026"
    f2 = d.strftime("%d.%m.%Y")
    
    # 3. "2026-04-10"
    f3 = d.strftime("%Y-%m-%d")
    
    # 4. "Apr 10, 2026"
    f4 = d.strftime("%b %d, %Y")
    
    return f1, f2, f3, f4

# Тест функции
d = date(2026, 4, 10)
formats = format_date_custom(d)
for f in formats:
    print(f)