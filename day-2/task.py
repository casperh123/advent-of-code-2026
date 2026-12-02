waypoints = list(open("input.txt").read().strip())

# waypoints = input()


def get_longest_waypoint(waypoint_pattern, histogram, prev):
    index = waypoint_pattern.index(prev)
    next = 0

    for i in range(6):
        value = histogram[index]

        if value >= 0:
            next = index
            histogram[index] = value - 1
            break
        else:
            index = (index - 1) % 6

    length = (next - waypoint_pattern.index(prev)) % 6

    return (next, length)


histogram = [0 for i in range(6)]
waypoint_pattern = ['r', 'o', 'y', 'g', 'b', 'v']

for waypoint in waypoints:
    index = waypoint_pattern.index(waypoint)
    histogram[index] = histogram[index] + 1

total = 0

route = ['r']

for waypoint in waypoints:
    get_longest_waypoint(waypoint_pattern, histogram, waypoint)
