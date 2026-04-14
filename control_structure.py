is_weather_cold = input("Hey!, is weather cold today, yes/no: ")
if is_weather_cold.lower() == "yes":
    print("So sorry to hear this, warmer days coming soon :)")
elif is_weather_cold.lower() == "no":
      print("Hurray! Enjoy Sunny weather :)") 
else:
     print("Kindly type yes or no as an answer")


'''
A comparison operator is a symbol or set of symbols that can be used in
programming to compare two values or expressions. It returns a Boolean
result (true or false).

== -> equal to
!= -> returns true if two values are not equal
>, <, >=, <=


logical operators: AND => and, OR => or, NOT => not
'''
smoothie = input("Hey!, Do you have both Strawberry and Banana, yes/no: ").strip().lower()
if smoothie == "yes":
     print("You can make a smoothie")

else: 
     print("You do not have the ingredients")



'''
for and while loop
for - countable controlled loop-you know how many iterations you want
while - conditional controlled loop-you don't know how many iterations before hand

Infinite loops are coding structures that continuously execute a block of
code due to a missing or incorrect condition.
They can cause a program to crash!

break:  
break is used to exit the loop prematurely. The loop
terminates immediately when the break keyword is met.

continue: 
continue is used to skip the rest of the code in the loop
for the current iteration only. It does not terminate, but
continues with the next iteration.
'''

'''
Functions allow programmers to organise a section of code and give them
a name related to what they do. They are a reusable block of code designed
to perform a specific task.

The return keyword is used to exit a function and return the value back to
where the function was called
'''

'''
A module is some code that has been written by somebody else, that you
can reuse in your programs.

import module name
from module name import package name
import module_name as alias
'''

'''

'''