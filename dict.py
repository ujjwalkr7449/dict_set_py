
li = []

a = int(input("How many numbers do you want to enter? "))

count = 0

for i in range(a):
    b = int(input("Enter a number: "))
    li.append(b)

    if b > 0:
        count += 1

print("Numbers:", li)
print("Total positive numbers:", count)


li = [10, -5, 20, -2, 0, 30]

count = sum(1 for x in li if x > 0)

print("Positive numbers:", count)

li = [10, 20, 10, 30, 20]

s = set(li)

print(s)
li = [10, 15, 20, 25, 30, 35]

count = 0

for x in li:
    if x % 2 != 0:
        count += 1

print("Odd numbers:", count)
#4. Find the sum of all numbers
li = [10, 20, 30, 40, 50]

total = sum(li)

print("Sum:", total)

#5. Find the largest number
li = [10, 50, 20, 80, 30]

largest = max(li)

print("Largest number:", largest)

#6. Find the smallest number
li = [10, 50, 20, 80, 30]

smallest = min(li)

print("Smallest number:", smallest)
#7. Remove duplicate numbers using set
li = [10, 20, 10, 30, 20, 40]

s = set(li)

print("Unique numbers:", s)
#8. Find the square of each number
li = [2, 3, 4, 5, 6]

for x in li:
    print("Square:", x * x)
    
#9. Separate positive and negative numbers
li = [10, -5, 20, -2, 0, 30]

positive = []
negative = []

for x in li:
    if x > 0:
        positive.append(x)
    elif x < 0:
        negative.append(x)

print("Positive numbers:", positive)
print("Negative numbers:", negative)

#10. Find numbers greater than 20
li = [10, 25, 15, 40, 50, 5]

for x in li:
    if x > 20:
        print(x)