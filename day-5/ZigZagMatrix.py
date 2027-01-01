n=int(input("Enter a number:"))
a=[]
print("Matrix:" )
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

for i in range(len(a)):
    if i%2==0:
        for j in range(len(a[i])):
            print(a[i][j],end=" ")
    else:        
        for j in range(len(a[i])-1,-1,-1):
            print(a[i][j],end=" ")            
            