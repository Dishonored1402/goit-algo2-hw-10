# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()

def create_schedule(subjects, teachers):
    uncovered_subjects = set(subjects) # Копія потрібна, бо ми будемо зменшувати цю множину
    schedule = []
    
    while uncovered_subjects:
        valid_candidates = []
        
        for t in teachers:
            # Дивимось, чи може викладач закрити щось із залишку предметів
            intersection = t.can_teach_subjects.intersection(uncovered_subjects)
            # Якщо може і ми його ще не взяли в розклад
            if intersection and t not in schedule:
                valid_candidates.append((t, intersection))
        
        # Якщо предмети залишились, а кандидатів немає
        if not valid_candidates:
            return None
            
        # Жадібний вибір: спочатку де більше предметів, потім де менший вік (-x[0].age)
        best_teacher, best_intersection = max(
            valid_candidates, 
            key=lambda x: (len(x[1]), -x[0].age)
        )
        
        # Записуємо предмети у викладача та додаємо його в розклад
        best_teacher.assigned_subjects = best_intersection
        schedule.append(best_teacher)
        
        # Віднімаємо закриті предмети
        uncovered_subjects -= best_intersection
        
    return schedule

if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    # Створення списку викладачів
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")