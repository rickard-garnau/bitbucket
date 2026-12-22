
def make_song(title: str, artist: str, year: int) -> dict:
    song = {"title": title, "artist": artist, "year": year}
    return song


def describe(song: dict) -> str:
    title = song["title"]
    artist = song["artist"]
    year = song["year"]
    description = f"{title} av {artist} ({year})"
    return description

def main():
    songs_data = [["Hey Ya", "Outkast", 2000], ["Hello", "Adele", 2016], ["Reign", "Kingdom of Giants", 2026]]
    for item in songs_data:
        song = make_song(item[0], item[1], item[2])
        description = describe(song)
        print(description)

if __name__ == '__main__':
    main()