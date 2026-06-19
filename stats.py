def count_words(text):
    return len(text.split())


def count_characters(text):
    counter = {}
    for elem in text.lower():
        if elem not in counter:
            counter[elem] = 1
        else:
            counter[elem] += 1
    return counter
