nome = input ("Nome do cliente:clear")
saldo = float (input("Digite o saldo do cliente:"))
Saque = float (input ("Digite o valor do saque:"))

#caso o saque for menor que zero, tem que dar invalido

if Saque <= 0:
    print ("valor do saque invalido!")
elif Saque > saldo:
    print ("valor insuficiente para realizar o saque!")
else:
    #saldo = saldo - Saque
    saldo -=Saque
    print (f"Saque realizado com sucesso. \n Seu saldo atual é R${saldo:.2f}")