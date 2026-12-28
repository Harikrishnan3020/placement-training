a=input("Enter a String:")
freq={}
for i in a:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
for i in freq:
    print(i+str(freq[i]),end=" ")            