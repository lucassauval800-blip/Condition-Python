temp1 = float(input("entrez une premier temperature en °C : "))
temp2 = float(input("entrez une deuxieme temperature en °C : "))
temp3 = float(input("entrez une troisieme temperature en °C : "))
if temp1 > temp2 and temp1 > temp3 :
    print(f"La temperature la plus haute est {temp1}°C")
elif temp2 > temp1 and temp2 > temp3 :
    print(f"La temperature la plus haute est {temp2}°C")
elif temp3 > temp1 and temp3 > temp2 :
    print(f"La temperature la plus haute est {temp3}°C")
