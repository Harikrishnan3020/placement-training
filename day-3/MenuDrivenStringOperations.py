a=(input("Enter a Input:"))

while True:
    print("string")
    print("1. String in upper")
    print("2. string in lower")
    print("3. string length")
    print("4. string reverse")
    print("5. Exit")

    choice=int(input("Enter your choice:"))
    match choice:
            case 1:
                print(a.upper())

            case 2:
                print(a.lower())  
            case 3:
                print(len(a))      
            case 4:
                print(a[::-1])   
            case 5:
                print("thank you")  
                break      
            case _:
              print("Invalid")
         
