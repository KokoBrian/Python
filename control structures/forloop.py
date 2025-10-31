# list of 10 numbers with even output using for loop
numbers = [1,2,3,4,5,6,7,8,9,10]

for num in numbers:
  if num%2==0:
    print(f"Even number is : {num}")
    

# List comprehension

#print each fruit in uppercase using for loop
fruits = ["apple","mango","orange","banana","pineaple","watermelon","lemon"]

for fruit in fruits:
  print(f"Fruit in the list: {fruit.upper()}")
  
#sum of list integers without using sum function with help of forloop
numbers = [1,2,3,4,5,6,7,8,9,10]

total = 0

for num in numbers:
  total+=num
  
print(f"The sum is: {total}")



