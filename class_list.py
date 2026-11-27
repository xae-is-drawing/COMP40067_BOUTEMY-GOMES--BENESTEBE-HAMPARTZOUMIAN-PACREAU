liste1 = [
("Austria", 22),
("Andorra", 32),
("Argentina", 47),
("Antigua and Barbuda", 53),
("Armenia", 69),
("Albania", 71),
("Azerbaidjan",81),
("Angola", 148),
("Afghanistan",181),
("Australia", 7),
("Algeria", 96),
("Bahamas",66),
("Bahrain", 38),
("Bangladesh", 130),
("Barbados", 69),
("Belarus", 65),
("Belgium", 10),
("Belize", 115),
("Benin",173),
]

liste_noms=[]
liste_classes=[]
for i in range(0, len(liste1)):
    liste_noms.append(liste1[i][0])
    idh=liste1[i][1]
    if idh<=48:
        liste_classes.append("Developped")
    elif idh<=96:
        liste_classes.append("Almost developped")
    elif idh<=144:
        liste_classes.append("Barely developped")
    else:
        liste_classes.append("Poor")

for i in range(0, len(liste_noms)):
    print(liste_noms[i],liste_classes[i])