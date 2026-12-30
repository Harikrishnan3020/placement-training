matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for i in range(len(matrix)):
    total=0
    for j in range(len(matrix[i])):
        total=total+matrix[i][j]
    print("sum:",i+1,":",total)    