"""
Q106: Word Lengths
Take a sentence as input. Print each word's length next to it. Example: Python (6) is (2) great (5).
(Homework)
"""

sentence = input("Enter a sentence: ")

words = sentence.split()

for word in words:
    print(f"{word} ({len(word)})", end=" ")