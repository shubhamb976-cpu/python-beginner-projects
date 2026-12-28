#Swapping of numbers without using third variable: first method:

num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))

num1, num2= num2, num1

print("Value of num1 after swapping:", num1)
print("Value of num2 after swapping:", num2)


#Second method:

num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))

num1= num1+num2
num2=num1-num2
num1=num1-num2

print("Value of num1 after swapping:", num1)
print("Value of num2 after swapping:", num2)
