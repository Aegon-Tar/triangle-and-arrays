from datetime import datetime
import math

def parse_date(date_str: str) -> datetime:
    """Вспомогательная функция для строгой проверки формата даты DD.MM.YYYY"""
    try:
        return datetime.strptime(date_str.strip(), "%d.%m.%Y")
    except ValueError:
        raise ValueError(f"Некорректный формат даты: '{date_str}'. Используйте DD.MM.YYYY")

def deadline_score(pass_date: str, deadline_date: str) -> int:
    """Определяет количество баллов за работу с учетом недель просрочки"""
    p_date = parse_date(pass_date)
    d_date = parse_date(deadline_date)

    # Если сдано вовремя или раньше дедлайна
    if p_date <= d_date:
        return 5

    # Считаем разницу в днях
    days_late = (p_date - d_date).days
    # Любая неполная неделя округляется в большую сторону (даже 1 день задержки — это 1 неделя)
    weeks_late = math.ceil(days_late / 7)

    # Оценка уменьшается на 1 балл за каждую неделю, но не может быть ниже 0
    return max(0, 5 - weeks_late)

def late_list(grades: dict, deadline_date: str) -> list[str]:
    """Возвращает список фамилий студентов, сдавших работу позже дедлайна"""
    d_date = parse_date(deadline_date)
    late_students = []

    for surname, pass_date_str in grades.items():
        p_date = parse_date(pass_date_str)
        if p_date > d_date:
            late_students.append(surname)

    # Возвращаем список фамилий в алфавитном порядке
    return sorted(late_students)

def main():
    while True:
        print("\n=== МЕНЮ ЗАДАНИЯ 3 (ВАРИАНТ 2) ===")
        print("1. Расчет баллов студента (deadline_score)")
        print("2. Поиск опоздавших студентов (late_list)")
        print("3. Выход")

        choice = input("Выберите пункт меню: ").strip()

        if choice == '1':
            pass_date = input("Введите дату сдачи (DD.MM.YYYY): ")
            deadline_date = input("Введите дату дедлайна (DD.MM.YYYY): ")
            try:
                score = deadline_score(pass_date, deadline_date)
                print(f"Итоговая оценка студента: {score} баллов")
            except ValueError as e:
                print(f"Ошибка: {e}")

        elif choice == '2':
            deadline_date = input("Введите дату дедлайна (DD.MM.YYYY): ")
            students_dict = {}
            print("Введите фамилии и даты сдачи (для завершения ввода оставьте фамилию пустой):")
            while True:
                surname = input("  Фамилия студента: ").strip()
                if not surname:
                    break
                p_date = input(f"  Дата сдачи для {surname} (DD.MM.YYYY): ")
                students_dict[surname] = p_date

            try:
                result = late_list(students_dict, deadline_date)
                print(f"Студенты, сдавшие работу позже срока: {result}")
            except ValueError as e:
                print(f"Ошибка в формате даты: {e}")

        elif choice == '3':
            print("Завершение работы.")
            break
        else:
            print("Некорректный выбор. Попробуйте еще раз.")

if __name__ == "__main__":
    main()
