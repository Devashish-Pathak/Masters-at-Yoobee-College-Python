# Wap that takes input from the user and converts the given celsius to fahrenheit and vice versa. It 
#shall show error as well if the user enters something wrong

#without using function 

"""
temp=input("Enter your temperature in the format F123 for Fahrenheit and C123 for Celsius")
if temp[0] == "F" or temp[0] == "f":
    celsius = (float(temp[1:]) - 32) * 5 / 9
    print(f"The converted temperature of {temp} is {celsius:.2f} in Celsius")

elif temp[0]== "C" or temp[0]=="c":
    fahrenheit= (float(temp[1:]) * 9 / 5) + 32
    print(f"The converted temperature of {temp} is {fahrenheit:.2f} in fahrenheit")    

else:
    print("Please Enter your temperature in the format F123 for Fahrenheit and C123 for Celsius")

"""

#using function

def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9
def to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32
temp = input("Enter temperature in the format F123 or C123: ")
if temp[0] == "F":
    celsius = to_celsius(float(temp[1:]))
    print(f"The converted temperature of {temp} is {celsius:.2f} in Celsius")
elif temp[0] == "C":
    fahrenheit = to_fahrenheit(float(temp[1:]))
    print(f"The converted temperature of {temp} is {fahrenheit:.2f} in Fahrenheit")
else:
    print("Please enter temperature in the format F123 or C123")