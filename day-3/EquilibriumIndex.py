a=list(map(int,input("Enter a Number:").split()))
for i in range(len(a)):
    left=sum(a[:i])
    right=sum(a[i+1:])
    if left==right:
        print("Equalibrium:",i)    