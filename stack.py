class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)
    
    def pop(self):
        try:
            return self._items.pop()
        except IndexError:
            raise IndexError("pop from empty stack") from None

    def __getitem__(self, key):
        return self._items[key]

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)
        # Or use a generator function
        # for item in self._items:
        #     yield item
        # Or
        # yield from self._items


def main():
    pass


if __name__ == "__main__":
    main()