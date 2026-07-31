Write a program to demonstrate arithmetic, relational, logical operators and use if else ladders to test Character Type.

a = int(input("Enter a number:"))
b = int(input("Enter another number:"))

print(a+b)
print(a**b)
print(a-b)
print(a/b)


if(a<b):
    print("b is greater")
elif(a == b):
    print("a and b are equal")
else:
    print("a is greater")


ch = input("Enter a alphabet:")
if 'A' <= ch <= 'Z':
    print("The character is an Uppercase Alphabet.")
elif 'a' <= ch <= 'z':
    print("The character is a Lowercase Alphabet.")
elif '0' <= ch <= '9':
    print("The character is a Digit.")
else:
    print("The character is a Special Symbol.")