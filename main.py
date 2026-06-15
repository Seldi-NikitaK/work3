class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_hw(self, reviewer, course, grade):
        """Студент не может оценивать ДЗ - этот метод теперь у Reviewer"""
        return 'Ошибка: студент не может оценивать домашние задания'

    def rate_lecture(self, lecturer, course, grade):
        """Студент выставляет оценку лектору за лекцию"""
        if isinstance(lecturer, Lecturer) and \
                course in lecturer.courses_attached and \
                course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        # Вычисляем среднюю оценку за ДЗ
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        avg_grade = sum(all_grades) / len(all_grades) if all_grades else 0

        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)

        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {avg_grade:.1f}\n'
                f'Курсы в процессе изучения: {courses_in_progress_str}\n'
                f'Завершенные курсы: {finished_courses_str}')

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() < other._get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() == other._get_average_grade()

    def _get_average_grade(self):
        """Вспомогательный метод для вычисления средней оценки"""
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades) if all_grades else 0


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Reviewer(Mentor):
    """Эксперт, проверяющий домашние задания"""

    def rate_hw(self, student, course, grade):
        """Выставление оценки студенту за домашнее задание"""
        if isinstance(student, Student) and \
                course in self.courses_attached and \
                course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    """Лектор, читающий курсы"""

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # Словарь оценок за лекции: {курс: [оценки]}

    def __str__(self):
        # Вычисляем среднюю оценку за лекции
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        avg_grade = sum(all_grades) / len(all_grades) if all_grades else 0

        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {avg_grade:.1f}')

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() < other._get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() == other._get_average_grade()

    def _get_average_grade(self):
        """Вспомогательный метод для вычисления средней оценки за лекции"""
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades) if all_grades else 0


# ============================================================================
# ЗАДАНИЕ 4: Полевые испытания
# ============================================================================

# Создаем по 2 экземпляра каждого класса
# Студенты
student1 = Student('Ольга', 'Алёхина', 'Ж')
student2 = Student('Иван', 'Петров', 'М')

# Лекторы
lecturer1 = Lecturer('Александр', 'Сидоров')
lecturer2 = Lecturer('Мария', 'Иванова')

# Рецензенты (эксперты)
reviewer1 = Reviewer('Пётр', 'Смирнов')
reviewer2 = Reviewer('Анна', 'Кузнецова')

# Назначаем курсы
student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']

student2.courses_in_progress += ['Python', 'Java']
student2.finished_courses += ['Алгоритмы']

lecturer1.courses_attached += ['Python', 'Git']
lecturer2.courses_attached += ['Python', 'Java']

reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Python', 'Java']

# ============================================================================
# Тестирование методов
# ============================================================================

print("=" * 50)
print("ТЕСТ 1: Проверка наследования (Задание 1)")
print("=" * 50)
print(f"isinstance(lecturer1, Mentor): {isinstance(lecturer1, Mentor)}")  # True
print(f"isinstance(reviewer1, Mentor): {isinstance(reviewer1, Mentor)}")  # True
print(f"lecturer1.courses_attached: {lecturer1.courses_attached}")
print(f"reviewer1.courses_attached: {reviewer1.courses_attached}")

print("\n" + "=" * 50)
print("ТЕСТ 2: Выставление оценок (Задание 2)")
print("=" * 50)

# Рецензент выставляет оценки студентам за ДЗ
print("\nРецензент оценивает ДЗ студентов:")
print(reviewer1.rate_hw(student1, 'Python', 10))  # None (успех)
print(reviewer1.rate_hw(student1, 'Python', 9))  # None (успех)
print(reviewer1.rate_hw(student1, 'Git', 8))  # None (успех)
print(reviewer2.rate_hw(student2, 'Python', 7))  # None (успех)
print(reviewer2.rate_hw(student2, 'Java', 9))  # None (успех)

print(f"\nОценки student1: {student1.grades}")
print(f"Оценки student2: {student2.grades}")

# Студент выставляет оценки лекторам за лекции
print("\nСтудент оценивает лекции:")
print(student1.rate_lecture(lecturer1, 'Python', 10))  # None (успех)
print(student1.rate_lecture(lecturer1, 'Python', 9))  # None (успех)
print(student1.rate_lecture(lecturer1, 'Git', 8))  # None (успех)
print(student2.rate_lecture(lecturer2, 'Python', 7))  # None (успех)
print(student2.rate_lecture(lecturer2, 'Java', 9))  # None (успех)

# Проверка ошибок
print("\nПроверка ошибок:")
print(student1.rate_lecture(lecturer1, 'Java', 8))  # Ошибка (Java не у lecturer1)
print(student1.rate_lecture(lecturer2, 'Python', 8))  # Ошибка (student1 не на Python у lecturer2)
print(student1.rate_lecture(reviewer1, 'Python', 6))  # Ошибка (reviewer не Lecturer)

print(f"\nОценки lecturer1 за лекции: {lecturer1.grades}")
print(f"Оценки lecturer2 за лекции: {lecturer2.grades}")

print("\n" + "=" * 50)
print("ТЕСТ 3: Магические методы (Задание 3)")
print("=" * 50)

print("\n--- Вывод объектов через print() ---")
print("\nРецензент:")
print(reviewer1)

print("\nЛектор:")
print(lecturer1)

print("\nСтудент:")
print(student1)

print("\n--- Сравнение лекторов ---")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")

print("\n--- Сравнение студентов ---")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 > student2: {student1 > student2}")
print(f"student1 == student2: {student1 == student2}")


# ============================================================================
# Функции для подсчета средних оценок (Задание 4, пункт 4)
# ============================================================================

def average_student_grades(student_list, course):
    """
    Подсчитывает среднюю оценку за домашние задания по всем студентам
    в рамках конкретного курса.

    :param student_list: список экземпляров класса Student
    :param course: название курса (строка)
    :return: средняя оценка или сообщение, если нет оценок
    """
    all_grades = []
    for student in student_list:
        if course in student.grades:
            all_grades.extend(student.grades[course])

    if not all_grades:
        return f'Нет оценок за ДЗ по курсу {course}'

    average = sum(all_grades) / len(all_grades)
    return f'Средняя оценка за ДЗ по курсу {course}: {average:.1f}'


def average_lecturer_grades(lecturer_list, course):
    """
    Подсчитывает среднюю оценку за лекции всех лекторов в рамках курса.

    :param lecturer_list: список экземпляров класса Lecturer
    :param course: название курса (строка)
    :return: средняя оценка или сообщение, если нет оценок
    """
    all_grades = []
    for lecturer in lecturer_list:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])

    if not all_grades:
        return f'Нет оценок за лекции по курсу {course}'

    average = sum(all_grades) / len(all_grades)
    return f'Средняя оценка за лекции по курсу {course}: {average:.1f}'


print("\n" + "=" * 50)
print("ТЕСТ 4: Функции подсчета средних оценок")
print("=" * 50)

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print(average_student_grades(students, 'Python'))
print(average_student_grades(students, 'Git'))
print(average_student_grades(students, 'Java'))

print(average_lecturer_grades(lecturers, 'Python'))
print(average_lecturer_grades(lecturers, 'Git'))
print(average_lecturer_grades(lecturers, 'Java'))