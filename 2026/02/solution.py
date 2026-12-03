from collections import Counter

ids = []

with open('input.txt') as file:
    sequence = file.readline().rstrip()

print(sequence)

for instruction in sequence:
    counter = 0
