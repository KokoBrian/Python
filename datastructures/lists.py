numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
three=[]
five=[]
notDivisibleby3_5 =[]
for num in numbers:
  if num%3==0 and num%5==0:
    print(f"{num} FizzBuzz")
  elif num%3==0:
    #print(f"{num} Buzz")
    three.append(num)
    print(f"Buzz: {three}")
  elif num%5==0:
    five.append(num)
    print(f"Fizz: {num}")
    
  else:
    notDivisibleby3_5.append(num)
    print(f"{notDivisibleby3_5}: Not divisible by both 3 and 5")