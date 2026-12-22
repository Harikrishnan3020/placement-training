arr=list(input("Enter a Number:").split())
k=int(input("Number of Rotation:"))
result=arr[k:]+arr[:k]
print("result")
print(" ".join(result))