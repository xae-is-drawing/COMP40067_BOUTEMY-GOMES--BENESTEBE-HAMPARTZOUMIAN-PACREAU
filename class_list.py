import csv


liste_train = [
    ("Austria", 22),
    ("Argentina", 47),
    ("Antigua and Barbuda", 53),
    ("Armenia", 69),
    ("Albania", 71),
    ("Azerbaijan", 81),
    ("Angola", 148),
    ("Afghanistan", 181),
    ("Australia", 7),
    ("Algeria", 96),
    ("The Bahamas", 66),
    ("Bahrain", 38),
    ("Bangladesh", 130),
    ("Barbados", 69),
    ("Belarus", 65),
    ("Belgium", 10),
    ("Belize", 115),
    ("Benin", 173),
    ("Zimbabwe", 153),
    ("Zambia", 154),
    ("Yemen", 184),
    ("Vietnam", 93),
    ("Venezuela", 121),
    ("Uzbekistan", 107),
    ("Uruguay", 48),
    ("United States", 17),
    ("United Arab Emirates", 15),
    ("Ukraine", 87),
    ("Uganda", 157),
    ("Turkmenistan", 95),
    ("Turkey", 51),
    ("Tunisia", 105),
    ("Trinidad and Tobago", 72),
    ("Tonga", 92),
    ("Togo", 161),
    ("East Timor", 142),
    ("Thailand", 76),
    ("Tanzania", 165),
    ("Tajikistan", 128),
    ("Syria", 162),
    ("Switzerland", 2),
    ("Sweden", 5),
    ("Suriname", 114),
    ("Sudan", 176),
    ("Sri Lanka", 89),
    ("South Korea", 20),
    ("Slovenia", 21),
    ("Singapore", 13),
    ("Sierra Leone", 185),
    ("Seychelles", 54),
    ("Serbia", 62),
    ("Senegal", 169),
    ("Saudi Arabia", 37),
    ("Samoa", 122),
    ("Saint Vincent and the Grenadines", 76),
    ("Saint Lucia", 103),
    ("Rwanda", 159),
    ("Russia", 64),
    ("Romania", 55),
    ("Republic of the Congo", 138),
    ("Portugal", 40),
    ("Poland", 35),
    ("Philippines", 117),
    ("Panama", 59),
    ("Pakistan", 168),
    ("Oman", 50),
    ("Norway", 2),
    ("Nigeria", 164),
    ("Niger", 188),
    ("Nicaragua", 123),
    ("New Zealand", 17),
    ("Netherlands", 8),
    ("Nepal", 145),
    ("Myanmar", 150),
    ("Mozambique", 182),
    ("Morocco", 120),
    ("Montenegro", 48),
    ("Mongolia", 104),
    ("Moldova", 86),
    ("Mexico", 81),
    ("Mauritania", 163),
    ("Malta", 24),
    ("Malaysia", 67),
    ("Bolivia", 108),
    ("Brazil", 84),
    ("Brunei", 60),
    ("Bulgaria", 55),
    ("Burkina Faso", 186),
    ("Burundi", 187),
    ("Cambodia", 151),
    ("Cameroon", 155),
    ("Cape Verde", 135),
    ("Chad", 190),
    ("Chile", 45),
    ("Colombia", 83),
    ("Comoros", 152),
    ("Costa Rica", 62),
    ("Croatia", 41),
    ("Cyprus", 32),
    ("Czech Republic", 29),
    ("Ecuador", 88),
    ("Egypt", 100),
    ("El Salvador", 132),
    ("Equatorial Guinea", 133),
    ("Eritrea", 178),
    ("Estonia", 36),
    ("Ethiopia", 180),
    ("Finland", 12),
    ("France", 26),
    ("Georgia", 57),
    ("Ghana", 143),
    ("Greece", 34),
    ("Guatemala", 137),
    ("Guinea", 179),
    ("Haiti", 166),
    ("Honduras", 139),
    ("Hungary", 46),
    ("Iceland", 1),
    ("India", 130),
    ("Indonesia", 113),
    ("Iran", 75),
    ("Iraq", 126),
    ("Republic of Ireland", 11),
    ("Israel", 27),
    ("Italy", 29),
    ("Ivory Coast", 157),
    ("Jamaica", 117),
    ("Jordan", 100),
    ("Kazakhstan", 60),
    ("Kenya", 143),
    ("Kuwait", 52),
    ("Kyrgyzstan", 117),
    ("Laos", 147),
    ("Latvia", 41),
    ("Lebanon", 102),
]


test_set_with_tags = [
    ("Bhutan", 125),
    ("Bosnia and Herzegovina", 74),
    ("Botswana", 111),
    ("Canada", 16),
    ("Central African Republic", 191),
    ("China", 78),
    ("Democratic Republic of the Congo", 171),
    ("Denmark", 4),
    ("Djibouti", 175),
    ("Dominican Republic", 89),
    ("Fiji", 111),
    ("Gabon", 108),
    ("The Gambia", 170),
    ("Germany", 5),
    ("Guinea-Bissau", 174),
    ("Guyana", 89),
    ("Japan", 23),
    ("Lesotho", 167),
    ("Liberia", 177),
    ("Libya", 115),
    ("Lithuania", 39),
    ("Luxembourg", 25),
    ("Madagascar", 183),
    ("Malawi", 172),
    ("Maldives", 93),
    ("Mali", 188),
    ("Mauritius", 73),
    ("Namibia", 136),
    ("Papua New Guinea", 160),
    ("Paraguay", 99),
    ("Peru", 79),
    ("Qatar", 43),
    ("Slovakia", 44),
    ("Solomon Islands", 156),
    ("South Africa", 106),
    ("Spain", 28),
    ("United Kingdom", 13),
    ("Vanuatu", 146),
]


def class_list(liste):
    liste_noms = []
    liste_classes = []
    for i in range(0, len(liste)):
        liste_noms.append(liste[i][0])
        idh = liste[i][1]
        if idh <= 48:
            liste_classes.append("Developped")
        elif idh <= 96:
            liste_classes.append("Almost developped")
        elif idh <= 144:
            liste_classes.append("Barely developped")
        else:
            liste_classes.append("Poor")

    return liste_noms, liste_classes






points = class_list(liste_train)
country_names = points[0]
country_classes = points[1]




with open("normalized-world-data.csv", mode="r", encoding="utf-8") as f:
    tab = list(csv.DictReader(f, delimiter=","))
    # tab -> [
    #     {"Country": "Afghanistan", "Density (P/Km2)": "0.23", "Agricultural Land (%)": "68.58", ...}


data_by_country = {}
for row in tab:
    country = row["Country"]
    values = []
    for col in row:
        if col != "Country":
            values.append(float(row[col]))
    data_by_country[country] = values
# data_by_country -> {
#     "Afghanistan": [0.23, 68.58, 2.52, ...],  # list of 24 floats




train_set = []
for name in country_names:
    train_set.append(data_by_country[name])
# train_set -> [ [0.41, 36.73, 0.32, ...],  ...] (139 lists of 24 floats)

test_set = []
for country in data_by_country:
    if country not in country_names:
        test_set.append(country)
# test_set -> ["Bosnia and Herzegovina", "Botswana", "Canada", "China", ...]


tags = country_classes
# tags -> ["Developped", "Developped", "Almost developped", ...] (139 strings, aligned with train_set)



test_country_names, test_country_classes = class_list(test_set_with_tags)

test_set = []
for country in data_by_country:
    if country not in country_names:
        test_set.append(country)