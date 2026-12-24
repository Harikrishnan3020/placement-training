num = int(input("Enter a number: "))

ones = ["zero", "one", "two", "three", "four", "five",
        "six", "seven", "eight", "nine"]

tens = ["", "", "twenty", "thirty", "forty", "fifty",
        "sixty", "seventy", "eighty", "ninety"]

special = ["ten", "eleven", "twelve", "thirteen", "fourteen",
           "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]

if num < 10:
    print(ones[num])

elif num < 20:
    print(special[num - 10])

elif num < 100:
    print(tens[num // 10], ones[num % 10])

else:
    h = num // 100
    r = num % 100

    print(ones[h], "hundred", end=" ")

    if r < 10 and r > 0:
        print(ones[r])
    elif r < 20 and r >= 10:
        print(special[r - 10])
    elif r >= 20:
        print(tens[r // 10], ones[r % 10])










n = 3

a = [
    [8, 1, 6],
    [3, 5, 7],
    [4, 9, 2]
]

magic = True

sum1 = sum(a[0])

# Check rows
for i in range(n):
    if sum(a[i]) != sum1:
        magic = False

# Check columns
for j in range(n):
    total = 0
    for i in range(n):
        total = total + a[i][j]

    if total != sum1:
        magic = False

# Check diagonals
d1 = 0
d2 = 0

for i in range(n):
    d1 = d1 + a[i][i]
    d2 = d2 + a[i][n-1-i]

if d1 != sum1 or d2 != sum1:
    magic = False

if magic:
    print("Magic Square")
else:
    print("Not a Magic Square")













