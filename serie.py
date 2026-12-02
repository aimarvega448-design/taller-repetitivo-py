canT = int(input("Ingrese la cantidad de terminos a generar: "))

conN = 0
termino = 1

while True:
    print(termino, ",")
    termino = termino + 2
    conN = conN + 1

    if not (conN < canT - 1):
        break

print(termino)
