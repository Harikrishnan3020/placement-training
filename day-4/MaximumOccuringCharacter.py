s=input("Enter the String:")
freq={}

for i in s:
    if i  in freq:
        freq[i]+=1
    else:
        freq[i]=1
max_count=max(freq.values())
for i in freq:
    if freq[i]==max_count:
        print("Maximum occuring element:",i)
        print("Frequency",max_count)