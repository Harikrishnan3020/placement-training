n=int(input("Enter a number matrix :"))
a=[]
print("matrix:")
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

for i in range(len(a)):
    for j in range(len(a)):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print(a[i][j],end=" ")    