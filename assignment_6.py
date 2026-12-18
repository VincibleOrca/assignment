#1
s = input()
print(s.upper())
#2
s = input()
vowels = "aeiou"
count = 0

for i in s.lower():
    if i.isalpha() and i not in vowels:
        count += 1

print("Consonants =", count)
#3
s = input()
vowels = "aeiou"
count = 0

for i in s.lower():
    if i in vowels:
        count += 1

print("Vowels =", count)
#4
s = input()
words = s.split()
print("Words =", len(words))
#5
s = input()

for i in s:
    if s.count(i) == 1:
        print(i)
        break
#6
s = input()
result = ""

for i in s:
    if not i.isdigit():
        result += i

print(result)
#7
s = input()
print(s.replace(" ", "_"))
#8
s = input()
print(s[::-1])
#9
s = input()

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
#10
s = input()
words = s.split()
longest = words[0]

for i in words:
    if len(i) > len(longest):
        longest = i

print(longest)
#11
s = input()
print(s.title())
#12
a, op, b = input().split()

a = int(a)
b = int(b)

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
