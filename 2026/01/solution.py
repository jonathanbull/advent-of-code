import csv
from collections import Counter

ids = []

with open('input.txt', 'r') as fd:
    reader = csv.reader(fd)
    for row in reader:
        ids.append(int(row[0]))

ordered_ids = Counter(ids).most_common()
solution_1 = ordered_ids[0][0] * ordered_ids[1][0] * ordered_ids[2][0]
solution_2 = ordered_ids[-1][0] * ordered_ids[-2][0] * ordered_ids[-3][0]

print('Solution 1: ' + str(solution_1))
print('Solution 2: ' + str(solution_2))
