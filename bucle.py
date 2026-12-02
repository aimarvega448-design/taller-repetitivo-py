cT = int(input("Ingrese la cantidad de term a generar: "))
cN = 0
term = 1

while cN < cT - 1:
    print(term, ",", end=" ")
    term = term + 2
    cN = cN + 1

print(term)
