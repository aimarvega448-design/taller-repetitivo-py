canE = int(input("Ingrese la cantidad de estudiantes: "))
apro = 0
repro = 0
conE = 0
suma = 0

while conE < canE:
    nota = float(input("Ingrese la nota: "))

    if nota > 3.0:
        apro = apro + 1
    else:
        repro = repro + 1

    suma = suma + nota
    conE = conE + 1

prom = suma / canE
print("aprobados", apro, "reprobados", repro, "promedio curso", prom)
