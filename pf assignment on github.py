#name = muhammad nouman saleem , sp25 bmd 015 pf assigment
#program 1
a = [1,2,4,2,5,2,6]

result = []
for x in a:
    if x != 2:
        result.append(x)

print(result)

#program no 2
nums = [9,2,11,7,11,3]

largest = nums[0]
second = None

for x in nums:
    if x > largest:
        second = largest
        largest = x
    elif x != largest:
        if second is None or x > second:
            second = x

print(second)

#program no 3
a = [10,20,30,40,50]

first = a[0]

for i in range(len(a)-1):
    a[i] = a[i+1]

a[-1] = first

print(a)

#program no 4
a = [1,2,3,4,5]
k = int(input("Enter index: "))

a.append(0)  # make space

for i in range(len(a)-1, k, -1):
    a[i] = a[i-1]

a[k] = 99

print(a)

#program no 5
a = [5,6,7,8,9,10]
k = int(input("Enter index: "))

for i in range(k, len(a)-1):
    a[i] = a[i+1]

a.pop()

print(a)

#program no 6
text = input("Enter sentence: ")
words = text.split()

longest = words[0]

for w in words:
    if len(w) > len(longest):
        longest = w

print(longest, len(longest))

#program no 7
text = input("Enter sentence: ")
words = text.split()

result = " | ".join(words)

print(result)

#program no 8
a = [3,3,2,3,1,2,4,4]

unique = []

for x in a:
    if x not in unique:
        unique.append(x)

print(unique)

#program no 9
a = [1,1,1,2,2,3,4,4]

printed = []

for x in a:
    if x not in printed:
        count = 0
        for y in a:
            if y == x:
                count += 1
        print(x, "->", count)
        printed.append(x)

#program no 10
a = [8,3,5,2,9,1]

n = len(a)

for i in range(n):
    for j in range(0, n-i-1):
        if a[j] > a[j+1]:
            temp = a[j]
            a[j] = a[j+1]
            a[j+1] = temp

print(a)