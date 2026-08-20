#WAP that takes a short message or sentence from the user and analyzes the words in it.The program should:
# * Convert the message to lowercase and remove extra spaces.
# * Split the message into individual words.
# * Count total words, unique words, and repeated words.
# * Check whether a specific word is present in the message.



s = input("Enter message/sentence:")
s.lower()
s.split()
total_words = len(s)
unique_words = len(set(s))
search_word = input("Enter word to search: ")
s.lower()
is_present = search_word in s
print(f"Total: {total_words}")
print(f"Repeated: {repeated_words}")
print(f"Present: {is_present}")
