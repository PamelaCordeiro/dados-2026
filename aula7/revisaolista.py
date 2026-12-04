paises = ["Beasil", "EUA", "China", "Chile", "Bolivia"]
pais = input ("Insira o pais que será removido da lista:")

if pais in paises:
    paises.remove(pais)
print(paises)