# Грязные импорты (импортируем всё из модулей)
from application.db.people import *
from application.salary import *

if __name__ == '__main__':
    print("Запуск через грязный импорт:")
    # Функции доступны напрямую, хотя мы не указывали их явно при импорте
    calculate_salary()
    get_employees()
