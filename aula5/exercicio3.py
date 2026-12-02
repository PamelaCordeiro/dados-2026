#3)Fazer um algoritmo para que seja lida uma determinada quantidade de números. O usuário deverá ser perguntado se deseja 
# continuar (S/s) caso outro caracter for digitado o
#  programa será finalizado somando o total dos números digitados e exibindo a média.


contador = 0
soma = 0 

while True:
   numero = int(input("Digite um numero:"))
   soma = soma + numero
   contador = contador + 1
   resposta = input ("Deseja continuar (sim ou não)?")
   if resposta != "sim":
        break
media = soma/contador
print (f"A soma é: {soma} \n A média é: {media}")
