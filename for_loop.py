total = 0

for number in range(3):

    print("total value is: " + str(total))
    print("this is run No " + str(number) + " inside the loop \n")
    total = total + 10

print("\nWe are outside the loop now")
print("The final value is: " + str(total))


x = 0

while x < 5:
    print(x)
    x += 1