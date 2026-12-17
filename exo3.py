temperature = int(input("Tapez une temperature en °C : "))
if temperature <= 0 :
    print("Gel")
elif 0 < temperature <= 25 :
    print("Normal")
elif 25 < temperature <= 35 :
    print("Chaud")
elif 35 < temperature :
    print("Canicule")