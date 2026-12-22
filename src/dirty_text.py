def parse_year(text: str) -> int:
    cleaned = text.strip()
    year = int(cleaned)
    if year not in range(1900, 2027):
        raise ValueError(f"{year} utanför scope")
    return year

def decade(year: int) -> int:
    decennium = (year // 10) * 10
    return decennium


def main():
    raw = [" 1982", "1986 ", " 2003 "]
    for r in raw:
        year = parse_year(r)
        decennium = decade(year)
        print(decennium)
   
if __name__ == '__main__':
    main()

