
"""
import math

pi = 3  # Global variable
print("Global pi =", pi)

def myfunc():
    pi = 4  # Local variable
    print("Pi in myfunc =", pi)

myfunc()
print("Global pi =", pi)
print("Math pi =", math.pi)
"""



"""
#UnboundLocalError: local variable 'x' referenced before assignment
x = 10
def blah():
    print(x)
    x = 20
blah()
"""

"""
x = 10
def blah():
    global x
    print("In blah, x =", x)
    x = 20
print("Initially, x =", x)
blah()
print("Post-blah, x =", x)
"""

"""
#finding the biggest number on the provided list
def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value > biggest:
            biggest= value
    return biggest
print(our_max(1, 4, 6, 3, 5, -6))
"""

def foo(x=42):
    print(x)
def foo2(x,y=10,*z):
    print(x,y,z)
print(foo(15))    