print("Hur gammal är du")

age = input()
age = int(age)

if age < 6:
    print("Din biljett koster 21 Kr")

elif age >= 7 and age < 20:
    print("Din biljett kostar 21 Kr")

elif age >= 20 and age < 65:
    print("Du är vuxen din kostar 32 Kr")

elif age >= 65:
    print("Din biljett kostar 21 Kr")

