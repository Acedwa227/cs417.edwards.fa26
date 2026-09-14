# Adam Edwards
# CS 417 Assignment 02
# 9/08/2026 
# Used ChatGPT and Claude AI to help with this assignment.

# Write a word frequency counter: How often does each word show up in an array of words? Print out a
# report. For your array of words, use the Declaration of Independence (https://www.archives.gov/founding-
# docs/declaration-transcript). How many times do the word "Rights" or "Right" show up?

def main():

    with open("declaration.txt", "r", encoding="utf-8") as file:
        declaration_text = file.read()

    declaration_text = declaration_text.replace("--", " ")
    words = declaration_text.split()

    clean_words = []

    for word in words:
        clean_word = word.strip(".,!?;:\"'()[]{}").lower()
        clean_words.append(clean_word)

    word_counts = {}

    for word in clean_words:
        if word in word_counts:
            word_counts[word] = word_counts[word] + 1
        else:
            word_counts[word] = 1

    print("Word Frequency Report")
    print("---------------------")
    print("right:", word_counts.get("right", 0))
    print("rights:", word_counts.get("rights", 0))
    print("total:", word_counts.get("right", 0) + word_counts.get("rights", 0))


if __name__ == "__main__":
    main()