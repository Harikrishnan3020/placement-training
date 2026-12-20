a=input("Enter a string 1:")
b=input("Enter a string 2:")
if len(a)!=len(b):
    print("Not Isomorphic")
else:
    c={}
    d={}
    for i in range(len(a)):
        if a[i] in c:
            if c[a[i]]!=b[i]:
                print("Not Isomorphic")
                break
            elif b[i] in d:
                print("Not Isomorphic")
                break
            else:
                c[a[i]]=b[i]
                d[b[i]]=a[i]
    else:
        print("Isopmorphic")            