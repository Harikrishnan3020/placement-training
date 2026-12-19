a=list(input("Enter a Number:").replace(" ",""))
b=[]    
for i in a:
    if i!="0":
        b.append(i)
for i in a:
    if i=="0":
        b.append(i)       
     
print(b)
print("".join(b))