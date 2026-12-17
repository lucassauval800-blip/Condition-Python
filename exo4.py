Batterie = int(input("Qu'elle est votre pourcentage de batterie : "))
if 100 >= Batterie >= 80 :
    print("Pleine")
elif 80 > Batterie >= 30 :
    print("Moyenne")
elif 30 > Batterie >= 10 :
    print("Faible")
elif 10 > Batterie >= 0:
    print("Critique")
else :
    print("Valeur invalide")
