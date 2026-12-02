#fazer a impressão somente dos numeros pares (1 a 10)

for i in range(1,11):
    if i % 2 == 0: 
        print (i)

 
i = 2  
while i < 11:
    if i % 2 == 0:
        print(f"{i}")
    i = i + 1