class Reverse:
    """Iterator for looping over a sequence backwards"""
    def __init__(self, data: str):
        self.data = data
        self.index = len(data)

    def __iter__(self):
        return self 

    def __next__(self):
        if self.index == 0:
            raise StopIteration
        self.index = self.index - 1
        return self.data[self.index]


def reverse(data):
    for index in range(len(data)-1, -1, -1):
        yield data[index]


def main():
    rev = Reverse("spam")
    rev = iter(rev)
    for char in rev:
        print(char)
    for char in reverse("golf"):
        print(char)


if __name__ == "__main__":
    main()