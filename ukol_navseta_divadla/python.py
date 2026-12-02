print("Vítejte v divadle!")
print("Základní cena vstupenky je 500 Kč.")

vek = float(input("Zadej svůj věk: ")) 
je_student = input("Jsi student? (ano/ne): ") .lower()
pocet_osob = int(input("Zadej počet osob: "))

zakladni_cena = 500

if pocet_osob >=4:
    typ_slevy = "skupinová sleva 25 %"
    cena_kus = zakladni_cena * 0.75
elif je_student == "ano" and vek < 26:
    typ_slevy = "Studentská sleva 30 %"
    cena_kus = zakladni_cena * 0.7
elif vek >= 65:
    typ_slevy = "seniorská sleva 20 %"
    cena_kus = zakladni_cena * 0.8
else:
    typ_slevy = "žádná sleva"
    cena_kus = zakladni_cena

celkova_cena = cena_kus * pocet_osob

print(f"Typ slevy: {typ_slevy}")
print(f"Cena za osobu: {cena_kus} Kč")
print(f"Celková cena: {celkova_cena} Kč")
