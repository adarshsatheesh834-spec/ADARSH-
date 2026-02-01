# This program reverses the digits of an integer entered by the user.
a=int(input("Enter a number: "))
digit = 0
while a>0:
    digit=digit*10+a%10
    a=a//10

print(digit)
