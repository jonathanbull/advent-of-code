from collections import Counter

sequence = list('roygbv')
# The sequence ordered as to maximise the furthest distance between colours
sequence_furthest = 'rvbgyo'


def distance_between_colours(start_color, end_color):
    start_index = sequence.index(start_color)
    end_index = sequence.index(end_color)
    if end_index < start_index:
        return len(sequence) - start_index + end_index
    elif end_index == start_index:
        return len(sequence)

    return end_index - start_index


with open('input.txt') as file:
    program = file.readline().rstrip()

program_by_frequency = dict(Counter(program).most_common())

program_rearranged = ''
for color in sequence_furthest:
    if color in program_by_frequency:
        program_rearranged += (color * program_by_frequency[color])

print('Program rearranged: {}'.format(program_rearranged))

total_distance = 0;
last_color = sequence[0]
for color in program_rearranged:
    distance = distance_between_colours(last_color, color)
    print('Robot travels distance {} to get to next {}'.format(distance, color))
    total_distance += distance
    last_color = color


print('Total distance traveled: {}'.format(total_distance))
