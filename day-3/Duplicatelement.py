a=list(map(int,input("Enter a Number:").split()))
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]==a[j]:
            print("Duplicate",a[i])
            break
