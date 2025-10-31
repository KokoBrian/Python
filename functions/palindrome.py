"""
Function version 1 

def is_Palindrome():
    word = input("Enter a word: ")
    reversedWord = word[::-1]
    print("*"*25)
    print("Palindrome version 1")
    print("*"*25)
    if reversedWord==word:
      print(f"{reversedWord} is palindrome! Original word:{word}")
    else:
      print(f"{reversedWord} not palindrome! Original word:{word}")
      
is_Palindrome()
"""

"""
Function version 1 
Here’s a curated list of **palindromic nouns and numbers** — words and digits that read the same forward and backward:

---

### 🔤 Palindromic Nouns
These are common nouns that are palindromes:

- **civic** – relating to a city or town
- **deed** – an action or legal document
- **level** – a position or height
- **madam** – a polite term for a woman
- **noon** – 12:00 PM
- **radar** – a detection system
- **racecar** – a fast car used in racing
- **refer** – to mention or direct attention to
- **rotor** – a rotating part of a machine
- **tenet** – a principle or belief

---

### 🔢 Palindromic Numbers
These numbers are symmetrical:

- **11**
- **22**
- **101**
- **121**
- **202**
- **333**
- **4444**
- **12321**
- **2002**
- **99999**
"""
def palindirome(newWord):
  reversedWord = newWord[::-1]
  print("Palindrome version 2")
  if reversedWord == newWord:
    return f"{reversedWord} is palindirome!"
  else:
    return f"{reversedWord} is not palindiromr"
  
newWord = input("Enter a word: ").lower()

print(palindirome(newWord))




