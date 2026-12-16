from iterator import SequenceIterator

class Iterable:
    def __init__(self, sequence):
        self._sequence = sequence

    def __iter__(self):
        return SequenceIterator(self._sequence)


def main():
    pass


if __name__ == "__main__":
    main()