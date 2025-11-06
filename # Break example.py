# Break example
for i in range(10):
    if i == 5:
        break
    print(i)
# Output: 0 1 2 3 4

# Continue example - skip current iteration
for i in range(5):
    if i == 4:
        continue
    print(i)
# Output: 0 1 3 4
