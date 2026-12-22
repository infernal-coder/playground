def main():
    for num in evens(10):
        print(num)


def evens(n):
    yield from range(0, n, 2)


if __name__ == "__main__":
    main()