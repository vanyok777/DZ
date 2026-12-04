from itertools import product

count = 0
for p in product('ЕГЭ', repeat=5):
    if p[0] in 'ЕЭ':
        count += 1
print(count)
