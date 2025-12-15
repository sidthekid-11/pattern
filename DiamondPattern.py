n=int(input("Enter Number of Rows: "))
if n%2==0:
    m=int(n/2)
else:
    m=int(n/2)+1
Space=m-1
for i in range(1,m+1):
    for j in range(1,Space+1):
        print(end=" ")
    Space=Space-1
    num=1
    for j in range(2*i-1):
        print(end=str(num))
        num=num+1
    print()
Space=1
for i in range(1,m):
    for j in range(1,Space+1):
        print(end=" ")
    Space=Space+1
    num=1
    for j in range(1, 2*(m-i)):
        print(end=str(num))
        num=num+1
    print()
    