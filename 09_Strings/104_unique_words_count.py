"""
Q104: Unique Words Count
Take a paragraph as input. Print the count of unique words in it (case insensitive).
"""
paragraph = input("Enter paragraph: ")

words = paragraph.lower().split()
unique_words = []

for word in words:
    if word not in unique_words:
        unique_words.append(word)

print("Unique words count:", len(unique_words))