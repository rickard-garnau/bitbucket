import json
from pathlib import Path

root_path = Path(__file__).parent.parent
path = Path(__file__).parent.parent / "data" / "config.json"


def load_config(path):
    with path.open("r", encoding="utf-8") as f:
        config = json.load(f)
        return config

    
def load_rows(table_name):
    table_path = root_path / "data" / f"{table_name}.json"
    with table_path.open("r", encoding="utf-8") as f:
        rows = json.load(f)
        return rows

def check_columns(table_name, rows, required):
    for row in rows:
        for column in required:
            if column not in row:
                raise ValueError(f"Tabell: {table_name}, rad {row} saknar {column}")
    return len(rows)
    
def main():
    config = load_config(path)
    tables = config["tables"]
    for table in tables:
        table_name = table["name"]
        required = table["columns"]
        rows = load_rows(table_name)
        count = check_columns(table_name, rows, required)
        print(table_name, count)

if __name__ == '__main__':
    main()