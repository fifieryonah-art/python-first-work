# A function is a named, block of code that performs a specific task
def add():
    num1, num2 = 20, 30
    print(num1 + num2)
# A fuction would be ignored until called upon
add()
# This function prints even numbers
def even():
    for number in range(10):
        if number % 2 == 0:
            print(number)
even() 
# This function prints odd numbers
def odd():
    for number in range(10):
        if number % 2 != 0:
            print(number)
odd()
#Functions are self contained, meaning any variable within the function cant't be accessed outside that function e.g
num3 = 10
# def my_stuff():
#     num1, num2 = 30, 50
# print(num1)
# Otherwise, the variables in a function are private or local to only the function
def my_input():
    name = input("Please enter your name")
    print(name)
my_input()
def jane():
    for item in range (10):
        print(item)
jane()