n=int(input("enter a matrix:"))
a=[]
print("enter matrix element:")
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

magic=True
sum1=sum(a[0])
for i in range(n):
    if sum(a[i])!=sum1:
        magic=False
for j in range(n):
    total=0
    for i in range(n):
        total=total+a[i][j]

    if total!=sum1:
        magic=False
d1=0
d2=0
for i in range(n):
    d1=d1+a[i][i]
    d2=d2+a[i][n-i-1]
if d1!=sum1 and d2!=sum1:
    magic=False
if magic:
    print("magic square")
else:
    print("no square")
    