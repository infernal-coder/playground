from collections.abc import Iterator

class SequenceIterator(Iterator):
    def __init__(self, sequence):
        self._sequence = sequence
        self._index = 0

    def __next__(self):
        if self._index < len(self._sequence):
            item = self._sequence[self._index]
            self._index += 1
            return item
        else:
            raise StopIteration


class SquareIterator:
    def __init__(self, sequence):
        self._sequence = sequence
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._sequence):
            item = self._sequence[self._index] ** 2
            self._index += 1
            return item
        else:
            raise StopIteration


class FibonacciIterator:
    def __init__(self, stop=10):
        self._stop = stop
        self._index = 0
        self._current = 0
        self._next = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < self._stop:
            self._index += 1
            fib_num = self._current
            self._current, self._next = (
                self._next,
                self._current + self._next
            )
            return fib_num
        else:
            raise StopIteration


def main():
    print("-> Sequence Iterator")
    for item in SequenceIterator([1,2,3,4]):
        print(item)

    print("-> Square Iterator")
    for item in SquareIterator([1,2,3,4,5]):
        print(item)

    print("-> Fibonacci Iterator")
    for item in FibonacciIterator():
        print(item)


if __name__ == "__main__":
    main()