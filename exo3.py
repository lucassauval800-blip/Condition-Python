temperature = float(input("Tapez une temperature en °C : "))
if temperature < 0 :
    print("Gel")
elif temperature <= 25 :
    print("Normal")
elif temperature <= 35 :
    print("Chaud")
else:
    print("Canicule")