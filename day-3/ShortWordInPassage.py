a=input("enter a sentence :")
word=a.split()
shortest=word[0]
for i in word:
    if len(i)<len(shortest):
        shortest=i
print("Shortest:",shortest)
print("Length:",len(shortest))
