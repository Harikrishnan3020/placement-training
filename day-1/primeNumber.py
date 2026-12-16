a=int(input("Enter a Number:"))
if a <= 1:
    print("Not prime")
else:
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            print(a,"not Prime number")
            break
    else:
        print(a,"prime number")    

