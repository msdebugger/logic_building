"""
Q107: Reverse Word Order
Take a sentence as input. Reverse the order of words (not the characters in each word). Example:
"Python is fun" -> "fun is Python".
"""

sentence = input("Enter a sentence: ")

words = sentence.split()

reversed_words = words[::-1]

result = " ".join(reversed_words)

print(result)