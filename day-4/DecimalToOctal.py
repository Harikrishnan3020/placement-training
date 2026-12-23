'''a=int(input("Enter a Number:"))
result=oct(a)
print("Result:",result)'''


num=int(input("Enter a Decimal:"))
octal=""
while num>0:
    remainder=num%8
    octal=str(remainder)+octal
    num=num//8
print("Octal:",octal)    