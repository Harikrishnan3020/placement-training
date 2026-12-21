a=input("Enter a string:")
result=""
for i in a:
    if i.isdigit():
        result=result+i
print("digits:",result)        