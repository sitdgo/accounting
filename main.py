from datetime import date

from application.db.people import get_employees
from application.salary import calculate_salary

if __name__ == '__main__':
    # Выводим текущую дату
    print(f"Текущая дата: {date.today()}")

    # Вызываем импортированные функции
    calculate_salary()
    get_employees()
