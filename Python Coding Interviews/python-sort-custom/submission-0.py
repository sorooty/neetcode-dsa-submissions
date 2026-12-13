from typing import List
# from math import abs


def get_word_lenght(word: str) -> int:
    return len(word)


def sort_words(words: List[str]) -> List[str]:
    # returns a new list of wds based on their lenght + DESCENDING sorting
    words.sort(key=get_word_lenght, reverse=True)
    return words


def get_abs(number: int) -> int:
    """returns the abs of a given number"""
    return abs(number)


def sort_numbers(numbers: List[int]) -> List[int]:
    # returns a NEW list of nmbs sorted based on their abs()
    # ascending order sorting + use abs()
    numbers.sort(key=get_abs)
    return numbers


# do not modify below this line
print(
    sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"])
)

print(sort_numbers([1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]))
