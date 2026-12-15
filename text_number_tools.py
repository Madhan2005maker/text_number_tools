def word_count(sentence):
    return len(sentence.split())


def longest_word(sentence):
    words = sentence.split()
    if not words:
        return "No words"
    return max(words, key=len)


def reverse_sentence(sentence):
    return sentence[::-1]


def is_prime(number):
    if number <= 1:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


# Main Program
sentence = input("Enter a sentence: ")
number = int(input("Enter a number: "))

print("\n----- RESULTS -----")
print("Word Count:", word_count(sentence))
print("Longest Word:", longest_word(sentence))
print("Reverse Sentence:", reverse_sentence(sentence))

if is_prime(number):
    print(number, "is a Prime Number")
else:
    print(number, "is not a Prime Number")