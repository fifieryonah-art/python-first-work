# data types are categories of values that we store in the memory eg
# 1 Numeric eg int, float, complex.
# 2 String
# 3 sequence eg list, tuple, and range
# 4 mapping eg dictionary
# 5 boolean
# 6 set
# integers (int) are whole numbers from 0 to any number
my_num = 200
print(type(my_num))
# A float is any number with a decimal point eg 0.0
my_num = 200.0
print(type(my_num))
# let my_num = 200;, or var my_num = 200;, if its for c language int my_num = 200;
# complex number
num1 = 2+3j
# string; 
# A string is a collection of characters eg our names, any values in qoutes is what we call a string
name1 = "Phionah"
my_num = "200"
# The process of creating a variable is called declaring
# The process of giving a value to a variable is called initializing or assigning
# Sequency datatype is a variable where we can store more than one value
# a list is identified by square bracets
numbers = []
numbers2 = [5, 10, 15]
print(name1)
print(type(numbers2))
print(numbers2)
print(numbers2[0])
print(numbers2[2])
print(numbers2[-1])
print(numbers2[1] + numbers2[-1])
my_stuff = ["Ozzy", 10, 20, [40, 60]]
print(my_stuff[3][0])
print(my_stuff[-1][-2])
animals = ["cat","dog", ["fish", "shark", ["rat", "duck",["donkey"]]]]
print(animals[2][2][0])
print(animals[-1][-1][-2])
name1 = "Alice"
print("hello" + "Alice")
name = "John"
print("My name is" + "John")
name = "Phionah"
print("my name is" + "phionah")
num1 = 10
num2 = 5
total = num1 + num2
print(total)
# List continued
my_stuff.append(1000)
print(my_stuff)
my_stuff.pop()
print(my_stuff)
# A taple is like a list takes on one or more values of any kind and id
my_tupple = (1,5,7,4,9)
print(my_tupple[4])
# mapping is a collection of values that are identified by their own keys or custom keys eg. 
#dictionary
car = {"name":"G-Wagon","model":"2025","color":"green"}
print(car.keys())
print(car.values())
# below am updating my dictionary name using a different value with the same key
car["name"] = "Hilux"
# am accessing all values in a dictionary
print(car.values())
print(car["model"])
my_things = {10,20,20,10,20}
print(my_things)
my_things.add(50)
print(my_things)
my_things.discard(10)
print(my_things)
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1 & set2)
print(set1 | set2)
print(set1 - set2)
print(set1 ^ set2)