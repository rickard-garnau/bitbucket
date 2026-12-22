def load_songs() -> list[dict]:
    songs = [
        {"title": "Crucified", "artist": "Northlane", "year": 2026},
        {"title": "Estranged", "artist": "Guns n' Roses", "year": 1991},
        {"title": "Money", "artist": "Pink Floyd", "year": 1973},
        {"title": "Jump", "artist": "Van Halen", "year": 1984}
    ]
    return songs

def only_after(songs: list[dict], year: int) -> list[dict]:
    result = []
    for song in songs:
        if song["year"] > year:
            result.append(song)
    return result



def titles(songs: list[dict]) -> list[str]:
    tracks = []
    for song in songs:
        tracks.append(song["title"])
    return tracks

def main():
    songs = load_songs()
    after = only_after(songs, 1985)
    name = titles(after)
    print(f"{name} efter 1985, bara titlarna")
    

if __name__ == '__main__':
    main()