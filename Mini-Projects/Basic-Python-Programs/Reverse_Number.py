#take input of the number here
num=int(input("Enter the number:"))

#write code to reverse the number here

#num=123
rev=0

while num>0:
    digit=num%10
    rev=rev*10+digit
    num=num//10


print(rev)
