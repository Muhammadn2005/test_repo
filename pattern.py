for i in range(1,6,1):
    for j in range(i):
        print (i, end=" ")
    print()
for i in range(5,1,-1):
    for j in range(1,i+1):
        print ("5", end=" ")
    print()
for i in range(1,9):
    for j in range(1,i+1):
        print ("", end=" ")
    print()
x = 1
for i in range(0,6):
    for j in range(0,i):
        print(x, end="  ")
    x=2*i+1
    print()