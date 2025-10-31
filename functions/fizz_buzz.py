"""
Function Practice Exercise #3: FizzBuzz

Task:
Write a function called `fizz_buzz(n) that returns a list of strings representing the numbers from 1 to n. But for multiples of 3, add "Fizz" instead of the number, for multiples of 5 add "Buzz", and for numbers which are multiples of both 3 and 5 add "FizzBuzz".

Example:
python
fizz_buzz(5)
 Output: ['1', '2', 'Fizz', '4', 'Buzz']

"""
def fizz_buzz(n):
  numbers = []
  for m in range(1, n+1):
    if m%3==0 and m%5==0:
      numbers.append("FizzBuzz")
    elif m%3==0:
      numbers.append("Fizz")
    elif m%5==0:
      numbers.append("Buzz")
    else:
      numbers.append(str(m))
  return numbers
  
#Example of usage
n=int(input("Enter a number: "))
print(f"Divisibility Test for {n} in { fizz_buzz(n)}")
  