def count_words(sentence):
    counts = {}

    for word in sentence.lower().split():
        if word in counts:
            if word.isalnum():  # Check if the word is alphanumeric
                counts[word] += 1
        else:
            counts[word] = 1

    return counts


print(count_words("hello hello"))   # expect {'hello': 2}