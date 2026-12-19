a=[10,20,15,40,35,20]
freq={}
for i in a:
    if i in freq:
        freq[i]=freq[i]+1
    else: 
        freq[i]=1
for i in freq:
    print(i,"=",freq[i])        
