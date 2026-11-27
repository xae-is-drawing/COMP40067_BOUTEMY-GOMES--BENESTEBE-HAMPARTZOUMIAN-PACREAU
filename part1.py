import csv
from part1_utils import clean_csv, normalize_csv

# Before begining the project, we need to clean the CSV
clean_csv()
normalize_csv()
"""
C - Preprocessing
"""

f = open("cleaned-world-data.csv", mode='r', encoding="utf-8")
tab = list(csv.DictReader(f, delimiter=","))
f.close()

# To stuff