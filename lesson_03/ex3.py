from student import Student
from courseGroup import CourseGroup

student1 = Student("Иван", "Иванов", 18, 1)
#student2 = Student("Петр", "Петров", 19, 1)
#student3 = Student("Данил", "Сидоров", 18, 1)

classmates = [
    Student("Петр", "Петров", 19, 1),
    Student("Данил", "Сидоров", 18, 1)
]

courseGroup = CourseGroup(student1, classmates)

print(courseGroup)