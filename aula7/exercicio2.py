#Escreva um programa que remova todos os elementos ímpares de uma lista.

lista = list(range(1,101)) #percorrer de 1 a 100

for numeros in lista:
        if numeros % 2 != 0:
            lista.remove(numeros)
print (lista)