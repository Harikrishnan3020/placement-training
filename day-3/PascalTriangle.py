n=int(input("Enter a row:"))
row=[]
for i in range(n):
    new_row=[1]*(i+1)
    for j in range(1,i):
        new_row[j]=row[j-1]+row[j]
    print(" "*(n-i),end="")
    print(*new_row)
    row=new_row