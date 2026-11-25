import csv

"""
Cleaning the data
"""

def clean_csv():
    """
    IN: /
    OUT: /
    Cleans the base CSV file, keeping only the useful columns and rows
    """

    # Deleting the unnecessary columns

    f = open("world-data-2023.csv", mode='r', encoding="utf-8")
    tab = list(csv.DictReader(f, delimiter=","))
    f.close()

    columns_kept = [
        "Country", "Density (P/Km2)", "Agricultural Land( %)", "Land Area(Km2)", 
        "Armed Forces size", "Birth Rate", "Co2-Emissions", "CPI", "Fertility Rate", 
        "Forested Area (%)", "Gasoline Price", "GDP", "Gross primary education enrollment (%)", 
        "Gross tertiary education enrollment (%)", "Infant mortality", "Life expectancy",
        "Maternal mortality ratio", "Minimum wage", "Out of pocket health expenditure", 
        "Physicians per thousand", "Population", "Population: Labor force participation (%)", 
        "Tax revenue (%)", "Total tax rate", "Unemployment rate"
    ]
    f_cleaned = open("cleaned-world-data.csv", mode='w', encoding="utf-8")
    write_cleaned = csv.DictWriter(f_cleaned, columns_kept)
    write_cleaned.writeheader()

    data_kept = []
    for i in tab:
        line = i
        line["Density (P/Km2)"] = line["Density\n(P/Km2)"]
        del line["Density\n(P/Km2)"]
        del line["Abbreviation"]
        del line["Latitude"]
        del line["Longitude"]
        del line["Urban_population"]
        del line["Official language"]
        del line["Calling Code"]
        del line["Capital/Major City"]
        del line["CPI Change (%)"]
        del line["Currency-Code"]
        del line["Largest city"]
        data_kept.append(line)
    write_cleaned.writerows(data_kept)

    f_cleaned.close()

    # Deleting the countries with too little information (missing 7 or more columns)

    f = open("cleaned-world-data.csv", mode='r', encoding="utf-8")
    tab = list(csv.DictReader(f, delimiter=","))
    f.close()

    list_incomplete_countries = []
    for line in tab: # Iterationg on every country (line)
        colonnes_manquantes = [] # Initializing the list of missing columns for the country
        for colonne in line: # Iteration over all data (columns)
            if line[colonne].strip() == "": # Check whether the cell is empty (or contains only spaces)
                colonnes_manquantes.append(colonne)
        if colonnes_manquantes: # If the country has missing data, we add it to our final list.
            pays_non_complet = [line["Country"], colonnes_manquantes]
            list_incomplete_countries.append(pays_non_complet)

    countries_to_delete = []
    for country in list_incomplete_countries:
        if len(country[1]) >= 7:
            countries_to_delete.append(country[0])

    index_of_countries_to_delete = []
    for i in range(len(tab)):
        if tab[i]["Country"] in countries_to_delete:
            index_of_countries_to_delete.append(i)

    for contry_index in index_of_countries_to_delete:
        tab.pop(contry_index)

    f_cleaned = open("cleaned-world-data.csv", mode='w', encoding="utf-8")
    write_cleaned = csv.DictWriter(f_cleaned, columns_kept)
    write_cleaned.writeheader()
    write_cleaned.writerows(tab)
    f_cleaned.close()
