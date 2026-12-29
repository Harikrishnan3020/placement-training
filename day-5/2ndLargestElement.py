a=[
    [10,70,80],
    [50,30,20],
    [20,1,5]
]
b=[]
for i in range(len(a)):
    for j in range(len(a[i])):
        b.append(a[i][j])
b=list(set(b))
b=sorted(b)
print("second largest:",b[-2])        