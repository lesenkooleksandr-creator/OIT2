
class university:
    # Статичне поле
    country = "Україна"

    def __init__(self, name, faculties, employees, students, city):
        self.__name = name
        self.__faculties = faculties
        self.__employees = employees
        self.__students = students
        self.__city = city

    # Приватний метод
    def __students_per_employee(self):
        return self.__students / self.__employees

    # Зовсім приватний метод
    def __total_people(self):
        return self.__employees + self.__students

    # Публічний метод для виклику приватного методу
    def students_per_employee(self):
        return self.__students_per_employee()

    # Метод визначення загальної кількості людей
    def total_people(self):
        return self.__total_people()

    # Статичний метод
    @staticmethod
    def people_count(university):
        return university.__total_people()

    # Метод отримання назви університету
    def get_name(self):
        return self.__name


# Створення університетів
un1 = university("ЧНУ", 12, 500, 1500, "Чернівці")
un2 = university("КНУ", 15, 1000, 5000, "Київ")
un3 = university("ЛНУ", 10, 600, 2000, "Львів")
un4 = university("ХНУ", 8, 400, 1000, "Харків")

universities = [un1, un2, un3, un4]

# Підрахунок усіх студентів
sum_students = 0

for un in universities:
    sum_students += un._university__students

print("Сума всіх студентів:", sum_students)

# Пошук університету з найменшим показником
min_university = universities[0]

for un in universities:
    if un.students_per_employee() < min_university.students_per_employee():
        min_university = un

print("Університет з найменшою кількістю студентів на одного співробітника:",
      min_university.get_name())

print("Студентів на одного співробітника:",
      min_university.students_per_employee())

# Використання статичного поля
print("Країна:", university.country)

# Використання статичного методу
print("Кількість людей у ЧНУ:", university.people_count(un1))
print("Кількість людей у КНУ:", university.people_count(un2))
