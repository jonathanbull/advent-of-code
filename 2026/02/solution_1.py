sequence = list('roygbv')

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

total_distance = 0;
last_color = sequence[0]
for color in program:
    distance = distance_between_colours(last_color, color)
    print('Robot travels distance {} to get to next {}'.format(distance, color))
    total_distance += distance
    last_color = color


print('Total distance traveled: {}'.format(total_distance))
