a=input("Enter a String:")
result=a.swapcase()
print(result)



a=input("Enter a String:")
result=[]
for ch in a:
    if 'A'<= ch <='Z':
        result.append(chr(ord(ch)+32))
    elif 'a'<=ch<='z':
        result.append(chr(ord(ch)-32))
    else:
        result=[]
print("".join(map(str,result)))            