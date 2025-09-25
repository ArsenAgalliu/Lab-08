
kategori = input("Kategori: ").lower()
sasia = int(input("Sasia: "))
karte = input("Ke karte studenti? (po/jo): ").lower()

match kategori:
    case "supa":
        cmimi_njesi = 120
    case "sallate":
        cmimi_njesi = 150
    case "pasta":
        cmimi_njesi = 220
    case "embelsire":
        cmimi_njesi = 180
    case _:
        print("Gabim: kategori e pavlefshme!")
        exit()

nen_total = cmimi_njesi * sasia

zbritje_perqindje = 0
if karte == "po":
    zbritje_perqindje += 10
if sasia >= 5:
    zbritje_perqindje += 5

vlera_zbritje = round(nen_total * zbritje_perqindje / 100, 2)
total = round(nen_total - vlera_zbritje, 2)

print("\n------------------------------")
print(f"Artikulli: {kategori} ({cmimi_njesi} Lek)")
print(f"Sasia: {sasia}")
print(f"Zbritje totale: {zbritje_perqindje}% (Vlera: {vlera_zbritje} Lek)")
print(f"Nën-total: {round(nen_total, 2)} Lek")
print(f"Totali: {total} Lek")
