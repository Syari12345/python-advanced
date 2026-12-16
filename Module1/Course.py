
from abc import ABC, abstractmethod


class Course:
    def __init__(self, name, no_students, hours):
        self.name = name
        self.no_students = no_students
        self.hours = hours

    def decrease_students(self, number):
        if self.no_students > number:
            if self.hours <= 60:
                self.no_students -= number
            else:
                print("Course hours should be less or equal to 60")
        else:
            print("The number is larger than actual students")
            self.no_students -= 1


class ProgrammingCourse(Course):
    def __init__(self, name, no_students, hours, teacher, language):
        super().__init__(name, no_students, hours)

        self.__teacher = teacher
        self.__language = language

    def __getattr__(self, item):
        if item == "teacher":
            return self.__teacher
        elif item == "language":
            return self.__language
        else:
            return "No attributes found"

    def __setattr__(self, key, value):
        if key == "teacher":
            object.__setattr__(self, '_ProgrammingCourse__teacher', value)

        elif key == "language":
            object.__setattr__(self, '_ProgrammingCourse__language', value)

        else:
            object.__setattr__(self, key, value)

    def change_teacher(self, teacher):
        self.teacher = teacher

    @property
    def course_info(self):
        return f"{self.name}: {self.__language} with {self.__teacher}"


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass


class CourseInfo(Printable):
    def __init__(self, name, teacher, students):
        super().__init__()
        self.name = name
        self.teacher = teacher
        self.students = students

    def print_info(self):
        return f"Course: {self.name}, Teacher: {self.teacher}, Students: {self.students}"


# Creating objects

c1 = ProgrammingCourse(
    "Programming",
    30,
    45,
    "John",
    "Python"
)

print(c1.course_info)

c1.__setattr__("teacher", "David")

print(c1.__getattr__("teacher"))

c1.decrease_students(5)

print(c1.no_students)

info = CourseInfo("Programming", "David", 25)

print(info.print_info())
