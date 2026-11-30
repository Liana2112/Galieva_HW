class Student:

    def __init__(self, name, firstName, age, course):
        self.name = name
        self.firstName = firstName
        self.age = age
        self.course = course

    def __str__(self):
        return f"{self.name} {self.firstName}, {self.age} лет, курс: {self.course}"