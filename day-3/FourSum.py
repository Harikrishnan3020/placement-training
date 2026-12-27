a=list(map(int,input("Enter the number:").split()))
target=int(input("Enter the targe:"))
result=[]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        for k in range(j+1,len(a)):
            for l in range(k+1,len(a)):
                total=a[i]+a[j]+a[k]+a[l]
                if total==target:
                    quad=[a[i],a[j],a[k],a[l]]
                    if quad not in result:
                        result.append(quad)
print("Four sum :",result)                            