valor1 = float (input("Digite o primeiro valor: "))
valor2 = float (input("Digite o segundo valor: "))
operacao = input("Digite a operação (+, -, *, /): ")
if operacao == "+":
    resultado = valor1 + valor2
    print(f"O resultado da soma é: {resultado:.1f}")
elif operacao == "-":
    resultado = valor1 - valor2
    print(f"O resultado da subtração é: {resultado}")
elif operacao == "*":
    resultado = valor1 * valor2
    print(f"O resultado da multiplicação é: {resultado:.1f}")
elif operacao == "/":
    resultado = valor1 / valor2
    print(f"O resultado da divisão é: {resultado:.1f}")