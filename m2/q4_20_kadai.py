list_a = range(5, 25)
list_b = []
for i in list_a:
    if not (i % 2 == 0):
        list_b.append(i)

print(list_b)
