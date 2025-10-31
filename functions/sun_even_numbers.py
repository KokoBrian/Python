"""

Awesome! Let’s dive into a Python exercise focused on **functions**. I’ll give you a problem, and you’ll try to solve it step by step. I’ll guide and check your answers as we go.

---

### 🧠 Exercise 1: Sum of Even Numbers

**Problem:**

Write a Python function called `sum_even_numbers` that takes a list of integers as input and returns the sum of all even numbers in the list.

---

### ✍️ Step 1: Define the function

Can you write the function definition and the logic to:
- Loop through the list
- Check if a number is even
- Add it to a running total



def sum_even_numbers(numbers):
  total = 0
  for num in range(numbers):
    if num%2==0:
       total+=num
      
  return total
numbers=int(input("Enter a number: "))
print(f"The sum of even numbers in the list is: {sum_even_numbers(numbers)}")

"""
def sum_even_numbers(numbers):
  total = 0
  for num in numbers:
    if num % 2 == 0:
      total += num
  return total

# Example usage:
numbers = [1, 2, 3, 4, 5, 6,7,8,9,10]
print(f"The sum of even numbers in the list {numbers} is : {sum_even_numbers(numbers)}")    