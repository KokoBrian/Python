def is_palindrome(text):
    # Normalize the text: lowercase and remove non-alphanumeric characters
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

# Example usage
user_input = input("Enter a word or phrase: ")
if is_palindrome(user_input):
    print(f"✅ '{user_input}' is a palindrome!")
else:
    print(f"❌ '{user_input}' is not a palindrome.")
    
"""
Great! Let’s level up with **Exercise 2: Check for Palindromes Using a Function**.

---
Problem:

Write a Python function called `is_palindrome` that takes a **string** as input and returns `True` if the string is a palindrome, and `False` otherwise.

---

Requirements:
- Ignore case sensitivity (e.g., "Madam" should be considered a palindrome).
- Ignore spaces and punctuation.

 Step 1: Define the function

Can you write the function that:
1. Converts the string to lowercase
2. Removes non-alphanumeric characters
3. Checks if the cleaned string is the same forward and backward

Send your code here and I’ll review it!



 Palindromic Phrases (ignoring spaces and punctuation)
• 	A man, a plan, a canal, Panama
• 	Was it a car or a cat I saw
• 	Madam, in Eden, I’m Adam
• 	Able was I ere I saw Elba
• 	Never odd or even

"""