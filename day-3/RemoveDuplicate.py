'''a=list(map(int,input("Enter a Number:").split()))
b=[]
for i in a:
    if a.count(i)>1 and i not in b:
        b.append(i)
print(b)'''


c=list(map(int,input("Enter a Number:").split()))
freq={}
result=[]
for i in c:
    if i in freq:
        freq[i]=freq[i]+1
    else:
        freq[i]=1
for i in freq:
    if freq[i]<=1:
        result.append(freq[i])
print(result)                    