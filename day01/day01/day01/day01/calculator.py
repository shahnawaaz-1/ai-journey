a = float(input("Pehla number: "))
op = input("Operator (+ - * /): ")
b = float(input("Doosra number: "))

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b == 0:
        print("Zero se divide nahi kar sakte")
    else:
        print(a / b)
else:
    print("Galat operator")
