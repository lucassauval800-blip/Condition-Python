annee = int(input("Ecrivez une année : "))
if annee % 4 == 0 and annee % 100 != 0 :
    print("L'année est bisextille")
elif annee % 400 == 0 :
    print("L'année est bisextille (exception)")
else :
    print("L'année n'est pas bisextille")