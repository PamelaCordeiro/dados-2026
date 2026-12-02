#Leia a idade de uma determinada quantidade de pessoas que também deverá ser informada pelo 
# usuário e diga no final quantos são de maior e menor idade.

contador = 0
maiores = 0
menores = 0 

while True:
   quantidade = int(input("Digite a quantidade de pessoas que deseja informar:"))
   quantidade = quantidade + 1
   resposta = input ("Deseja continuar (sim ou não)?")
   idade = int(input(f"Digite a idade da pessoa: "))
   idade = idade + 1 
   if resposta != "sim":
        break
if idade >= 18:
        maiores = maiores + 1
else:
        menores = menores + 1
print (f"Quantidade maiores de idade: {maiores} \n Quantidade menores de idade: {menores}")