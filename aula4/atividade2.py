idade = 20
possui_habilitação = True
if idade >= 18 and possui_habilitação:
    print ("Pode dirigir")
else:
    print ("não pode dirigir")
#ternário
print ("Pode dirigir" if idade >=18 and possui_habilitação else "Não pode dirigir")

