arr_1=list(map(int,input("Enter a Number:").split()))
arr_2=list(map(int,input("Enter a Number:").split()))
result=[]
for i in arr_1:
    if i not in result:
        result.append(i)
for i in arr_2:
    if i not in result:
        result.append(i)
print("result:",sorted(result))                