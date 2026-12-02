
class NumberIterator:

    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):

        if self.current > self.stop + 0.000001:
            raise StopIteration

        value = round(self.current, 2)

        self.current += self.step

        return value


obj = NumberIterator(0.0, 1.0, 0.25)

for num in obj:
    print(num)
