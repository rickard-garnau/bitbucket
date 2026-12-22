from pathlib import Path
import csv
base_path = Path(__file__).parent.parent
tracks_path = base_path / "data" / "tracks.csv"

with open(tracks_path, encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        year_text = row['Year']
        year = int(year_text)
        row['Year'] = year
        print(row) 


    
def load_rows(table_name: dict):    
    with table_path.open("r", encoding="utf-8") as f:
        rows = json.load(f)
        required = table["columns"]
        return required
        print(type(load_rows))
    
def check_columns(table_name: dict, rows, required):
    for row in rows:
        for column in required:
            if column not in row:
                raise ValueError(f"Tabell: {table_name}, rad {row} saknar {column}")
                return table_name, row, column
                

if __name__ == "__main__":
    load_config(path)
    tables = config["tables"]
        for table in tables:
            table_name = table["name"]
            table_path = path.parent.parent / f"data/{table_name}.json"
    load_rows(table_name)
    check_columns()
    main()
config = load_config(path)
print(type(config))

