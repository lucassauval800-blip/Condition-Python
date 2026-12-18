temp = float(input("Écrivez une température en °C : "))
humidite = int(input("Écrivez une humidité en % : "))

if 19 <= temp <= 24 and 40 <= humidite <= 60:
    print("La salle est confortable")
elif (temp < 19 or temp > 24) and 40 <= humidite <= 60:
    print("La température n'est pas bonne")
elif 19 <= temp <= 24 and (humidite < 40 or humidite > 60):
    print("L'humidité n'est pas bonne")
else:
    print("L'humidité et la température ne sont pas bonnes")
