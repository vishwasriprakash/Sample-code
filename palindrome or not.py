# Write a program to check if the given number is a palindrome:

a=int(input("A: "))
temp=a
rev=0

while(temp>0):
    c=temp%10
    rev= (rev*10)+c
    temp=temp//10
if(a==rev):
    print("Palindrome")
else:
    print("Not Palindrome")