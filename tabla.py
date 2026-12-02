canN = int(input("Ingrese la cantidad de numeros: "))

while canN < 0:
    canN = int(input("Ingrese una cantidad mayor o igual a 0: "))

for num in range(1, canN + 1):
    print(num, num * num, num + num * num)
