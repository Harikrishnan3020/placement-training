'''a=input("Enter a Number:")
result=int(a,2)
print("Result:",result)'''


a=input("Enter a Decimal:")
decimal=0
power=0
for i in a[::-1]:
    decimal=decimal+int(i)*(2**power)
    power+=1
print("Decimal:",decimal)    
