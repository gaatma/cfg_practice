print("Hello World")

#writing a multiple line strings

'''
This is Kofi, my lttle brother who is now a software developer at Google and will soon own His own Company
Love you so much Kofi ):
String
Float
integer
boolean

Operators = + , x, /, -

Division / Divide
Integer Division //Returns the largest whole number from the division
Modulus % Returns the remainder
of a division

string operators
are specifically designed to combine, repeat, or check text

In in Check if a substring
exists in a string
result = "a" in "apple"
# result = True
'''

a = 29

print(a//6)

result = "a" in "apple"
print(result)

result = "b" not in "apple"
print(result)

game = (float(input("how old are you 10 years ago: ")) + 10)

print(game)

#The input function always returns a string

#String formatting
'''
Using the .format() method
 Using f-strings
'''
name = input("Hell dear, input your name: ")
age = input("Please input your age: ")
message =  f"Hello {name}, you are {age} years old"

print(message)

fruits = ["Banana", "Orange", "Water melon"]
for i, items in enumerate(fruits, start =1):
    print(f"{i}. {items}")
print(fruits[:-2])

#list
'''
how to access a list = list_name[0]
Replacing items in a list = list_name[0] = "Hello"
adding iteams to a list = .extend() => list_name.extend(["Apple", 5,7])
.pop() = remove last item in a list
ADD
my_list.append(4) adds 4 to the end of the list
my_list.insert(1, 'a') adds an 'a' to the list at index 1
my_list.extend([4,5])extends the list by adding [4,5] to the end
REMOVE
my_list.remove(4) removes the first occurrence of the number 4
from the list
my_list.pop() removes the last item from the list
my_list.clear() removes all items from the list

'''
'''
SKILL APPLICATION AND KNOWLEDGE ACQUISITION:
+ What is Python?
+ How do I run a Python script?
+ What is syntax?
+ What are data types?
+ What is user input?
+ What are lists?'''