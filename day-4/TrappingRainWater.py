a=list(map(int,input("Enter the height of the building:").split()))
water=0
for i in range(len(a)):
    left=max(a[:i+1])
    right=max(a[i:])
    level=min(left,right)
    water=water+level-a[i]
print("Trapped Water:",water)    
