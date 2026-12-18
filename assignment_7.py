#1
s = input()
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print(d)
#2
s = input().split()
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print(d)
#3
s = input()
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

max_char = s[0]

for i in d:
    if d[i] > d[max_char]:
        max_char = i

print(max_char)
#4
s = input()
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in s:
    if d[i] == 1:
        print(i)
        break
#5
a, b = input().split()

d1 = {}
d2 = {}

for i in a:
    if i in d1:
        d1[i] += 1
    else:
        d1[i] = 1

for i in b:
    if i in d2:
        d2[i] += 1
    else:
        d2[i] = 1

if d1 == d2:
    print("Anagram")
else:
    print("Not Anagram")
#6
d = {'a': 1, 'b': 2, 'c': 3}
new = {}

for i in d:
    new[d[i]] = i

print(new)
#7
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'c': 4}

d = {}

for i in d1:
    d[i] = d1[i]

for i in d2:
    d[i] = d2[i]

print(d)
#8
words = input().split()
d = {}

for i in words:
    length = len(i)

    if length in d:
        d[length].append(i)
    else:
        d[length] = [i]

print(d)
#9
words = input().split()
d = {}

for i in words:
    letter = i[0]

    if letter in d:
        d[letter].append(i)
    else:
        d[letter] = [i]

print(d)
#10
n = int(input())
d = {}

for i in range(n):
    name, score = input().split()
    d[name] = int(score)

print(d)

max_key = list(d.keys())[0]

for i in d:
    if d[i] > d[max_key]:
        max_key = i

print(max_key)
#11
s = input().lower()

d = {
    'vowels': 0,
    'consonants': 0
}

vowels = "aeiou"

for i in s:
    if i in vowels:
        d['vowels'] += 1
    elif i.isalpha():
        d['consonants'] += 1

print(d)
#12
s = input().split()

d = {
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5
}

total = 0

for i in s:
    if i in d:
        total += d[i]

print(total)
#13
n = 4
d = {}

for i in range(n):
    name, score = input().split()
    d[name] = int(score)

print(d)

for i in d:
    if d[i] >= 60:
        print(i, "Pass")
    else:
        print(i, "Fail")
#14
d = {
    'name': 'Ali',
    'age': None,
    'city': '',
    'role': 'dev'
}

new = {}

for i in d:
    if d[i] != None and d[i] != '':
        new[i] = d[i]

print(d)
print(new)