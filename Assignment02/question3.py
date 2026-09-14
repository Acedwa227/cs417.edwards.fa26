# Adam Edwards
# CS 417 Assignment 02
# 9/13/2026
# Used ChatGPT and Claude AI to help with this assignment.

# Write a function that counts the characters in a string input by the user.
# Write a main function that calls this function and displays the string
# and number of characters.


def count_characters(user_string):
    return len(user_string)


def main():
    user_string = input("Enter a string: ")

    character_count = count_characters(user_string)

    print("String:", user_string)
    print("Number of characters:", character_count)


if __name__ == "__main__":
    main()