import csv
from statistics import median

original_csv = "data/world-data-2023.csv"
cleaned_csv = "data/cleaned-world-data.csv"
cleared_csv = "data/cleared-world-data.csv"
normalized_csv = "data/normalized-world-data.csv"

"""
Cleaning the data
"""

def clean_csv():
    """
    IN: /
    OUT: /
    Cleans the base CSV file, keeping only the useful columns and rows
    """

    f = open(original_csv, mode='r', encoding="utf-8")
    tab = list(csv.DictReader(f, delimiter=","))
    f.close()

    # Deleting the unnecessary columns (and renaming some)

    columns_kept = [
        "Country", "Density (P/Km2)", "Agricultural Land (%)", "Land Area (Km2)", 
        "Armed Forces size", "Birth Rate", "Co2-Emissions", "CPI", "Fertility Rate", 
        "Forested Area (%)", "Gasoline Price", "GDP", "Gross primary education enrollment (%)", 
        "Gross tertiary education enrollment (%)", "Infant mortality", "Life expectancy",
        "Maternal mortality ratio", "Minimum wage", "Out of pocket health expenditure", 
        "Physicians per thousand", "Population", "Population: Labor force participation (%)", 
        "Tax revenue (%)", "Total tax rate", "Unemployment rate"
    ]
    f_cleaned = open(cleaned_csv, mode='w', encoding="utf-8")
    write_cleaned = csv.DictWriter(f_cleaned, columns_kept)
    write_cleaned.writeheader()

    data_kept = []
    for i in tab:
        line = i
        line["Density (P/Km2)"] = line["Density\n(P/Km2)"]
        line["Agricultural Land (%)"] = line["Agricultural Land( %)"]
        line["Land Area (Km2)"] = line["Land Area(Km2)"]
        del line["Density\n(P/Km2)"]
        del line["Agricultural Land( %)"]
        del line["Land Area(Km2)"]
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

    f = open(cleaned_csv, mode='r', encoding="utf-8")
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
        if len(country[1]) >= 4:
            countries_to_delete.append(country[0])

    tab = [row for row in tab if row["Country"] not in countries_to_delete]

    # Removing unnecessary characters

    for country in tab:
        country["Agricultural Land (%)"] = country["Agricultural Land (%)"][:-1]
        country["Forested Area (%)"] = country["Forested Area (%)"][:-1]
        country["Gasoline Price"] = country["Gasoline Price"][1:-1]
        country["GDP"] = country["GDP"][1:-1].replace(",", "")
        country["Gross primary education enrollment (%)"] = country["Gross primary education enrollment (%)"][:-1]
        country["Gross tertiary education enrollment (%)"] = country["Gross tertiary education enrollment (%)"][:-1]
        country["Minimum wage"] = country["Minimum wage"][1:-1]
        country["Out of pocket health expenditure"] = country["Out of pocket health expenditure"][:-1]
        country["Population: Labor force participation (%)"] = country["Population: Labor force participation (%)"][:-1]
        country["Tax revenue (%)"] = country["Tax revenue (%)"][:-1]
        country["Total tax rate"] = country["Total tax rate"][:-1]
        country["Unemployment rate"] = country["Unemployment rate"][:-1]
        country["CPI"] = country["CPI"].replace(",", "")
        country["Density (P/Km2)"] = country["Density (P/Km2)"].replace(",", "")
        country["Land Area (Km2)"] = country["Land Area (Km2)"].replace(",", "")
        country["Armed Forces size"] = country["Armed Forces size"].replace(",", "")
        country["Co2-Emissions"] = country["Co2-Emissions"].replace(",", "")
        country["Population"] = country["Population"].replace(",", "")
        
    # Filling the missing values with the median

    for col in columns_kept:
        if col == "Country": # Skip this column
            continue
        # Retrieve all valid values ​​to calculate the median
        valeurs_numeriques = []
        for row in tab:
            val = row[col].strip()
            if val != "":
                try:
                    valeurs_numeriques.append(float(val))
                except ValueError:
                    pass    
        # If there are values, we calculate the median
        if valeurs_numeriques:
            mediane = median(valeurs_numeriques)
            # Missing values ​​are replaced by the median
            for row in tab:
                if row[col].strip() == "":
                    row[col] = str(mediane)

    # Saving into a new file

    f_cleaned = open(cleaned_csv, mode='w', encoding="utf-8")
    write_cleaned = csv.DictWriter(f_cleaned, columns_kept)
    write_cleaned.writeheader()
    write_cleaned.writerows(tab)
    f_cleaned.close()




def clear_csv():
    """
    IN: /
    OUT: /
    Cleans the base CSV file
    """

    f = open(original_csv, mode='r', encoding="utf-8")
    tab = list(csv.DictReader(f, delimiter=","))
    f.close()

    # Deleting the unnecessary columns (and renaming some)

    columns_kept = [
        "Country", "Density (P/Km2)", "Agricultural Land (%)", "Land Area (Km2)", 
        "Armed Forces size", "Birth Rate", "Co2-Emissions", "CPI", "CPI Change (%)", "Fertility Rate", 
        "Forested Area (%)", "Gasoline Price", "GDP", "Gross primary education enrollment (%)", 
        "Gross tertiary education enrollment (%)", "Infant mortality", "Life expectancy",
        "Maternal mortality ratio", "Minimum wage", "Out of pocket health expenditure", 
        "Physicians per thousand", "Population", "Population: Labor force participation (%)", 
        "Tax revenue (%)", "Total tax rate", "Unemployment rate", "Urban_population"
    ]
    f_clear = open(cleared_csv, mode='w', encoding="utf-8")
    write_clear = csv.DictWriter(f_clear, columns_kept)
    write_clear.writeheader()

    data_kept = []
    for i in tab:
        line = i
        line["Density (P/Km2)"] = line["Density\n(P/Km2)"]
        line["Agricultural Land (%)"] = line["Agricultural Land( %)"]
        line["Land Area (Km2)"] = line["Land Area(Km2)"]
        del line["Density\n(P/Km2)"]
        del line["Agricultural Land( %)"]
        del line["Land Area(Km2)"]
        del line["Abbreviation"]
        del line["Latitude"]
        del line["Longitude"]
        del line["Official language"]
        del line["Calling Code"]
        del line["Capital/Major City"]
        del line["Currency-Code"]
        del line["Largest city"]
        data_kept.append(line)
    write_clear.writerows(data_kept)

    f_clear.close()

    # Deleting the countries with too little information (missing 7 or more columns)

    f = open(cleared_csv, mode='r', encoding="utf-8")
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
        if len(country[1]) >= 4:
            countries_to_delete.append(country[0])

    tab = [row for row in tab if row["Country"] not in countries_to_delete]

    # Removing unnecessary characters

    for country in tab:
        country["Agricultural Land (%)"] = country["Agricultural Land (%)"][:-1]
        country["Forested Area (%)"] = country["Forested Area (%)"][:-1]
        country["Gasoline Price"] = country["Gasoline Price"][1:-1]
        country["GDP"] = country["GDP"][1:-1].replace(",", "")
        country["Gross primary education enrollment (%)"] = country["Gross primary education enrollment (%)"][:-1]
        country["Gross tertiary education enrollment (%)"] = country["Gross tertiary education enrollment (%)"][:-1]
        country["Minimum wage"] = country["Minimum wage"][1:-1]
        country["Out of pocket health expenditure"] = country["Out of pocket health expenditure"][:-1]
        country["Population: Labor force participation (%)"] = country["Population: Labor force participation (%)"][:-1]
        country["Tax revenue (%)"] = country["Tax revenue (%)"][:-1]
        country["Total tax rate"] = country["Total tax rate"][:-1]
        country["Unemployment rate"] = country["Unemployment rate"][:-1]
        country["CPI"] = country["CPI"].replace(",", "")
        country["CPI Change (%)"] = country["CPI Change (%)"][:-1].replace(",", "")
        country["Density (P/Km2)"] = country["Density (P/Km2)"].replace(",", "")
        country["Land Area (Km2)"] = country["Land Area (Km2)"].replace(",", "")
        country["Armed Forces size"] = country["Armed Forces size"].replace(",", "")
        country["Co2-Emissions"] = country["Co2-Emissions"].replace(",", "")
        country["Population"] = country["Population"].replace(",", "")
        country["Urban_population"] = country["Urban_population"].replace(",", "")
        
    # Filling the missing values with the median

    for col in columns_kept:
        if col == "Country": # Skip this column
            continue
        # Retrieve all valid values ​​to calculate the median
        valeurs_numeriques = []
        for row in tab:
            val = row[col].strip()
            if val != "":
                try:
                    valeurs_numeriques.append(float(val))
                except ValueError:
                    pass    
        # If there are values, we calculate the median
        if valeurs_numeriques:
            mediane = median(valeurs_numeriques)
            # Missing values ​​are replaced by the median
            for row in tab:
                if row[col].strip() == "":
                    row[col] = str(mediane)

    # Saving into a new file

    f_clear = open(cleared_csv, mode='w', encoding="utf-8")
    write_clear = csv.DictWriter(f_clear, columns_kept)
    write_clear.writeheader()
    write_clear.writerows(tab)
    f_clear.close()



def normalize_csv(file_to_normalize, output_file):
    """
    IN: file_to_normalize: the file to normalize, output_file: the file where the normilized output should go
    OUT: /
    Normalizes all numerical columns from cleaned-world-data.csv on a scale from 0 to 100
    and saves the result into normalized-world-data.csv
    """
    f = open(file_to_normalize, mode='r', encoding="utf-8")
    reader = csv.DictReader(f, delimiter=",")
    columns_kept = reader.fieldnames
    tab = list(reader)
    f.close()

    # Normalization of each column (except Country) between 0 and 100
    for col in columns_kept:
        if col == "Country":
            continue

        # Retrieve all numerical values of the column to find min and max
        valeurs = [float(row[col].replace(",", "")) for row in tab]
        val_min = min(valeurs)
        val_max = max(valeurs)

        # Apply Min-Max scaling (0 to 100) to every row
        for row in tab:
            if val_max != val_min:
                val_norm = ((float(row[col].replace(",", "")) - val_min) / (val_max - val_min)) * 100
                row[col] = str(round(val_norm, 2))
            else:
                row[col] = "0.0"

    # Saving into a new file
    f_norm = open(output_file, mode='w', encoding="utf-8", newline="")
    write_norm = csv.DictWriter(f_norm, columns_kept)
    write_norm.writeheader()
    write_norm.writerows(tab)
    f_norm.close()


# Before begining the project, we need to clean the CSV
clean_csv()
clear_csv()
normalize_csv(cleaned_csv, normalized_csv)