
def split_words(text: str) -> list[str]:
    words = text.split()
    return words

def count_long(words: list[str], min_len: int) -> int:
    count = []
    for w in words:
        if len(w) >= min_len:
            count.append(w)
    return len(count)

def longest(words: list[str]) -> str:
    res = ""
    for word in words:
        if len(word) > len(res):
            res = word
    return res
    



def main():
    text = "Quizet har tio frågor om svensk popmusik"
    words = split_words(text)
    longest_word = longest(words)
    min_len = 5
    count = count_long(words, min_len)
    
    print(f"Antal ord med minst {min_len} bokstäver är: {count} st")
    print(f"Det längsta ordet är {longest_word}")


if __name__ == "__main__":
    main()