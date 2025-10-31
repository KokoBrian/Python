numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# numbers = int(input("Enter a number: "))
three=[]
five=[]
threeFive=[]
notDivisibleby3_5 =[]
for num in numbers:
#for num in range(numbers):
  if num%3==0 and num%5==0:
      threeFive.append(num)
      
  elif num%3==0:
    #print(f"{num} Buzz")
    three.append(num)
    
  elif num%5==0:
    five.append(num)
    
    
  else:
    notDivisibleby3_5.append(num)
    

print(f"FizzBuzz: {threeFive}")
print(f"Buzz: {three}")
print(f"Fizz: {five}")
print(f"{notDivisibleby3_5}: Not divisible by both 3 and 5")