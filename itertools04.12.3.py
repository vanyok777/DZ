from itertools import permutations

vowels = set('ЕАИ')
count = 0

for p in permutations('ГЕРАСИМ'):
    if all((p[i] in vowels) != (p[i + 1] in vowels) for i in range(6)):
        count += 1

print(count)
