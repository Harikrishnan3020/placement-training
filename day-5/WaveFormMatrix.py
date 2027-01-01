n=int(input("Enter a number:"))
a=[]
print("Matrix:" )
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

for j in range(len(a)):
    if j%2==0:
        for i in range(len(a)):
            print(a[i][j],end=" ")
    else:        
        for i in range(n-1,-1,-1):
            print(a[i][j],end=" ")            
            
