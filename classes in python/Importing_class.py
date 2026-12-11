from subclass_and_superclass import Person

class Student(Person):
    def __init__(self, name, address, age, student_id):
        super().__init__(name, address, age)
        self.student_id = student_id
        self.courses = []

    def enrol_in_course(self, course_code):
        self.courses.append(course_code)


student1 = Student("Bob", "456 Main St", 22, "S101")

student1.enrol_in_course("CS101")
student1.enrol_in_course("CS102")

print(student1.describe())
student1.greet()
print(student1.courses)