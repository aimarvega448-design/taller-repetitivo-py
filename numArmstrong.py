num = int(input("Ingrese un numero: "))
copianum = num
contadorcifra = 0

while copianum > 0:
    cifra = copianum % 10
    copianum = copianum // 10
    contadorcifra = contadorcifra + 1

sumacifra = 0
copianum = num

while copianum > 0:
    cifra = copianum % 10
    copianum = copianum // 10
    sumacifra = sumacifra + cifra ** contadorcifra

if num == sumacifra:
    print(num, "es un numero de Armstrong")
else:
    print(num, "no es un numero de Armstrong")
