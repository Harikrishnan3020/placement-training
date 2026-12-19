a=input("Enter a Word:")
freq={}
for i in a:
    if i in freq:
        freq[i]=freq[i]+1
    else:
        freq[i]=1 
        
print(freq)
for i in freq:
    print(i,"=",freq[i])        
