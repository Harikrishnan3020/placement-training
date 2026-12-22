arr1=list(map(int,input("Enter a Number:").split()))
odd=[]
even=[]
for i in arr1:
    if  i%2==0:
        even.append(i)
    else:
        odd.append(i)  
        
print("Even:",even)
print("Odd:",odd)
print(" ".join(map(str,even)))
print(" ".join(map(str,odd)))

