word=input("Enter a Word:")
for i in word:
    if word.count(i)>1:
        print("First Repeating Character:",i)
        break
    else:
        print("No Repeating Character")
        