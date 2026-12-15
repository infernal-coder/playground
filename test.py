class SequenceIterator:
    def __init__(self: SequenceIterator, sequence: str):
        self._sequence = sequence
        self._index = 0
        self._length = len(self._sequence)

    def __iter__(self) -> SequenceIterator:
        return self

    def __next__(self):
        if self._index < self._length:
            item = self._sequence[self._index]
            self._index = self._index + 1
            return item
        else:
            raise StopIteration


def main():
    pass


if __name__ == "__main__":
    main()