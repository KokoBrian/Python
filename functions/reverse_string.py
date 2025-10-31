"""

🔁 **Function Practice Exercise #4: Reverse a String Recursively**

**Task:**  
Write a function called `reverse_string(s)` that takes a string `s` and returns its reverse using recursion.

**Example:**
```python
reverse_string("hello")  # Output: "olleh"
```

**Hint:**  
Think about the base case (when the string is empty or has one character), and how you can peel off one character at a time and reverse the rest.

"""

def reverse_string(s):
    # Base case: if the string is empty or has one character, return it
    if len(s) <= 1:
        return s
    # Recursive case: last character + reverse of the rest
    return s[-1] + reverse_string(s[:-1])

# Example usage
print(reverse_string("hello"))     # Output: "olleh"
print(reverse_string("madam"))     # Output: "madam"
print(reverse_string(""))          # Output: ""
print(reverse_string("recursion")) # Output: "noisrucer"