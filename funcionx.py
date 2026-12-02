print("Ingrese el maximo valor para x:")
valorx = int(input())

while valorx < 0:
    valorx = int(input("Ingrese un valor mayor o igual a 0: "))

for x in range(0, valorx + 1, 2):
    fun = x * x * x + x * x - 5
    print("Para x =", x, "f(x) =", fun)
