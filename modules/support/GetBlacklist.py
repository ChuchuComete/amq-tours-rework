import csv

def get_blacklist(path):
    with open(path, "r") as f:
        reader = csv.reader(f)
        blacklist = [row for row in reader]
    return blacklist