def main():
    print("-> Sequence Generator")
    for number in sequence_generator([1,2,3,4]):
        print(number)

    print("-> Square Generator")
    for number in square_generator([1,2,3,4,5]):
        print(number)


def sequence_generator(sequence):
    for item in sequence:
        yield item


def square_generator(sequence):
    for item in sequence:
        yield item ** 2


if __name__ == "__main__":
    main()