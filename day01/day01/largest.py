a = int(input("Pehla: "))
b = int(input("Doosra: "))
c = int(input("Teesra: "))
if a >= b and a >= c:
    print("Sabse bada:", a)
elif b >= c:
    print("Sabse bada:", b)
else:
    print("Sabse bada:", c)
