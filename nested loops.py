#1
for i in range(1, 5):
    for j in range(1, i+1):
        print(j, end="")
    print()


#2
n = 4
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="")
    print()


#3
for i in range(1,4):
    for j in range(1,4):
        print(f"{i} x {j} = {i*j}", end=" ")
    print()


#4
i=3
while i>0:
    j=i
    while j>0:
        print(j, end="")
        j-=1
    print()
    i-=1


#5
i=1
while i<=4:
    j=1
    while j<=i:
        print((i+j) % 2, end="")
        j+=1
    print()
    i+=1


#6
rows=5
for i in range(1, rows + 1):
    for j in range(i):
        print(i, end="")
    print()


#7
n=3
for i in range(n):
    print(" " * (n-i-1) + "*" * (i+1))
for i in range(n - 1, 0, -1):
    print(" " * (n-i) + "*" * 1)


#8
i=1
while i<=4:
    j=1
    while j<=4:
        print("#", end="")
        j+=1
    print()
    i+=1


#9
for i in range(2, 12, 4):
    for j in range(i, i+4, 2):
        print(j, end="")
    print()


#10
for i in range(5):
    for j in range(5):
        if (i+j) % 2 == 0:
            print("X", end="")
        else:
            print("O", end="")
    print()
