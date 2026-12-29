n=int(input("Enter the number of matrix:"))
a=[]
print("matric element:")
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)
#important
for i in range(len(a)):
        a[i]=a[i][::-1]
for i in range(len(a)):    
    print(a[i])        
