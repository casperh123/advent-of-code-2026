histogram = dict()

numbers = [int(line) for line in open("input.txt")]

for number in numbers:
    if (number in histogram):
        value = histogram.get(number)

        value = value + 1

        histogram[number] = value

    else:
        histogram[number] = 1

values = list(histogram.items())

values.sort(key=lambda kv: kv[1], reverse=False)


final = values[0][0] * values[1][0] * values[2][0]

print(final)
