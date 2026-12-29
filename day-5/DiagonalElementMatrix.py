n=int(input("Enter a Matrix :"))
a=[]
print("Matrix:")
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

print("Diagonal element:")
for i in range(len(a)):
    diagonal =a[i][i]
    print(diagonal)
