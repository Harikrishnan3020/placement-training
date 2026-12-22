arr1=list(map(int,input("Enter a Number:").split()))
arr2=list(map(int,input("Enter a Number:").split()))
result=[]
for i in arr1:
    if i in arr2:
        if i not in result:
            result.append(i)
print("Intersection:",result)  
    