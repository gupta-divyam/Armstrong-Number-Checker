num = int(input("Enter a number: "))
temp = num
total = 0
n = len(str(num))

while temp > 0:
    digit = temp % 10
    total += digit ** n
    temp //= 10

if num == total:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
