PI_VALUE = 3.14159

numbers = [10, 20, 30, 40, 50]


def calculate_statistics(numbers):
    average = sum(numbers) / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)

    return average, maximum, minimum


def display_results():
    should_display_results = True

    if should_display_results:
        statistics = calculate_statistics(numbers)
        print("Resultados:", statistics)


for index in range(len(numbers)):
    print("Elemento", index, ":", numbers[index])


display_results()
