a=list(map(int,input("Enter the stock price:").split()))
buy=a[0]
profit=0
for i in range(1,len(a)):
    if a[i]<buy:
        buy=a[i]
    elif a[i]-buy>profit:
        profit=a[i]-buy
print("Max Profit:",profit)    