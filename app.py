"""
def print_highest_mark(marks):
    print(max(marks))
def highest_mark(marks):
    return max(marks)
marks = [78, 92, 85]

print_highest_mark(marks)
top=highest_mark(marks)
print(top+5)

"""
 
#Class in python
"""
class Student:
    def __init__(self, name, mark):
        self.name= name
        self.mark=mark
    def has_passed(self):
        return self.mark >=50

ava = Student ("Ava", 92)
leo = Student ("Lei", 42)  

print(ava.has_passed())
print(leo.has_passed())
"""

#some string methods
"""
s="hello world"
print(s.capitalize())
print(s.find("h", 0, 4))
print(s.lower())
print(s.upper())
print(s.startswith("world",6))
"""



"""Write a simple Python program that asks the user to enter their first and last names, separated by a single space. The user may enter the names in lowercase, uppercase, or a mixture of both.

The program should:
- Use the find() method to locate the space between the names.
- Use string slicing to extract the first and last names.
- Use the capitalize() method on each name.
- Print "Hi" followed by the two formatted names."""


name = input("Enter your first and last name: ")
space = name.find(" ")

first_name = name[0:space]
last_name = name[space + 1:]

first_name = first_name.capitalize()
last_name = last_name.capitalize()

print(f"Hi, {first_name} {last_name}")
