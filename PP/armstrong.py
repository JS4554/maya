# Armstrong number check in Python

n = int(input("Enter number: "))
armstrong = n
sum_val = 0

while n != 0:
    r = n % 10
    sum_val += r ** 3
    n //= 10

if armstrong == sum_val:
    print("This is an Armstrong number")
else:
    print("This is not an Armstrong number")

    
