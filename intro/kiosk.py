print("Hej vad vill du köpa vi har detta")
print("Glass för 20 Kr")
print("Varmkorv för 15 Kr")
print("Läsk för 15 Kr")
print("Vi Har också godis för 10")

glass_price = 20
korv_price = 15
läsk_price = 15
godis_price = 10

produkt = input()

if produkt == "glass":
    print("Vill du ha en eller flera glassar")

antal = input()
antal = int(antal)

print("Då blir det",antal * glass_price)

if produkt == "korv":
    print("Hur många korvar vill du ha")

antal = input()
antal = int(antal)

print("Då blir det",antal * korv_price)
if produkt == "läsk":
    print("Hur många läsk vill du ha")

antal = input()
antal = int(antal)

print("Då blir det",antal * läsk_price)
if produkt == "godis":
    print("hur mycket godis vill du ha")
antal = input()
antal = int(antal)

print("Då blir det",antal * godis_price)




