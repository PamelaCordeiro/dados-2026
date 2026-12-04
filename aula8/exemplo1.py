#numero = int (input("Digite um número:"))
#print(60/numero)   #neste caso, se dividir por 0 vai dar erro. fazer tratamento de erro com try (tentativa) e except (excessão)

try:
    numero = int(input("Digite um número:"))
    print (60/numero) #caso digite 0 o codigo é abortado caindo na except:
    print("continuação de programa...")
except ZeroDivisionError:
    print("Não é possível dividir número por zero!")
print ("fim de programa!")
