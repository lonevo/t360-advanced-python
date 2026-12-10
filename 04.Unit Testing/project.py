def is_anagram(str1, str2):
    return sorted(str1) == sorted(str2)

def is_anagram2(str1, str2):
    result = False
    if len(str1) != len(str2):
        return result

    for letter in str1:
        gotThisLetter = False
        for char in str2:
            if letter == char:
                gotThisLetter = True
                break
        if not gotThisLetter:
            return result
    return True


def conunt_letters(string):
    letter_count = {}
    for letter in string:
        if letter in letter_count:
            letter_count[letter] += 1
        else:
            letter_count[letter] = 1
    return letter_count

print(is_anagram("listen", "silent"))  # True
print(is_anagram("hello", "world"))    # False

print("2: " + str(is_anagram2("listen", "silent")))  # True
print("2: " + str(is_anagram2("hello", "world")))    # False

print(conunt_letters("hello"))  # {'h': 1, 'e': 1, 'l': 2, 'o': 1}
