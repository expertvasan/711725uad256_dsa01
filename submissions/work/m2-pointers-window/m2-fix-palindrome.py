
def is_palindrome(word):
    return word.lower() == word[::-1].lower()

word = "Racecar"
print(is_palindrome(word))

word = "Python"
print(is_palindrome(word))
