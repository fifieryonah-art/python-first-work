# An operator is a symbol or a character that tells a computer what to do with an operant 
# = assignment operator
#an operant is what an operator works upon eg any value
# six categories of operators in python
# arithmetic operators
# assignment operators
# comparison operators
# logical operators
# special operators
# bit_wise operators 
#additional
num1, num2 = 10, 20
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
#floor division
print(num1 // num2)
#gives power
print(num1 ** num2)
#gives you the remainder
print(num1 % num2)
#assignment operators we use to store a value in a memory or valueable
name = "Fifie"
#additional operators
num1 += 2  # num1 = num1+2
print(num1)
num1 -= 2
print(num1)
num1 *= 2
print(num1)
num1 /= 2
print(num1)
num1 //= 2
print(num1)
# comparison operator ==(eaqual to)
print(num1 == num2)
# comparison operator !=(not equal to)
print(num1 != num2) 
print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)
# logical operators
print((num1 < num2) and (num2 > num1)) # for both conditions should be true
print((num1 > num2) or (num2 > num1)) # for or one of the conditions be true
print(not True)
print(not False)
#special operators(identity and membership)
# identity operators (is and is not)
print(num1 is not num2)
print(num1 is num2)
print(num1 is num1)
#membership operators(in and not in)
name = "Phionah"
print("h" in name)
print("l" not in name)
print("l" in name)
