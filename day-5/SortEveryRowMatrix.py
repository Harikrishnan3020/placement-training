n=int(input("Enter a matrix:"))
a=[]
print("Matrix:")
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)
for i in range(len(a)):
    a[i]=sorted(a[i]) # (or) a[i].sort()
    print(a[i])        