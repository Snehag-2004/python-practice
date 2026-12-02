
def cumulativeAverage():

    numbers = []

    def calculate(num):
        numbers.append(num)

        average = sum(numbers) / len(numbers)

        print("Cumulative Average:", average)

    return calculate


avg = cumulativeAverage()

n = int(input("Enter count: "))

for i in range(n):
    num = int(input("Enter number: "))
    avg(num)
