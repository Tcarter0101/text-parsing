# Text Parsing Assignment

# Step 1: Word and Character Count Using a List

text = "Python is fun and Python is easy to learn"

words = text.split()

word_count = text.split()

word_count = len(words)
character_count = len(text)

print("Words:", words)
print("Word count:", word_count)
print("Character count:", character_count)

# Create a histogram of word frequencies using a list

unique_words = []

for word in words:
    if word not in unique_words:
        unique_words.append(word)

print("\nWord Frequency Histogram:")
for word in unique_words:
    frequency = words.count(word)
    print(word, '*' * frequency)

# Step 2: Word Frequency Using a Dictionary

word_frequency = {}

for word in words:
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1

print("\nWord Frequencies Using a Dictionary:")

for word, frequency in word_frequency.items():
    print(word, frequency)

# Step 3: Find Phone Numbers and Email Addresses

import re

contact_info = """
Call 555-123-4444 or 404-555-7890.
Email john@example.com or mary@gmail.com.
"""

phone_numbers = re.findall(r"\d{3}-\d{3}-\d{4}", contact_info)
email_addresses = re.findall(r"[\w\.-]+@[\w\.-]+", contact_info)

print("\nPhone Numbers:")
print(phone_numbers)

print("\nEmail Addresses:")
print(email_addresses)

# Step 4: Create New Hotmail Email Addresses

hotmail_addresses = []

for email in email_addresses:
    username = email.split("@")[0]
    new_email = username + "@hotmail.com"
    hotmail_addresses.append(new_email)

print("\nNew Hotmail Email Addresses:")
print(hotmail_addresses)



