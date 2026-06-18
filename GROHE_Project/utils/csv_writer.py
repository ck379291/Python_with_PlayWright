import csv

def write_data(file_name, row):

    with open(
        file_name,
        "a",
        encoding="utf-8",
        newline=""
    ) as f:

        writer = csv.writer(f)
        writer.writerow(row)