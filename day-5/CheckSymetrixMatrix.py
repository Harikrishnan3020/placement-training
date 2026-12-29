n=int(input("Enter a matrix:"))
a=[]
print("matrix:")
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)
symetric=True
for i in range(len(a)):
    for j in range(len(a)):
        if a[i][j]!=a[j][i]:
            symetric=False
if symetric:
    print("Symetric")
else:
    print("Not a symetric")  
                  