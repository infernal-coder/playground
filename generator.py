def main():
    for number in sequence_generator([1,2,3,4]):
        print(number)


def sequence_generator(sequence):
    for item in sequence:
        yield item


if __name__ == "__main__":
    main()