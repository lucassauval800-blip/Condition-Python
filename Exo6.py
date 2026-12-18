annee = int(input("Ecrivez une année : "))
if annee % 4 == 0 and annee % 100 != 0 :
    print("L'année est bissextille")
elif annee % 400 == 0 :
    print("L'année est bissextille (exception)")
else :
    print("L'année n'est pas bissextille")