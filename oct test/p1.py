n = int(input("Enter a number: "))
temp = n
digit = 0

while temp> 0:
    digit+=temp%10
    temp =temp//10



if n%digit == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")