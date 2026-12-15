def main():
    print("-> Sequence Generator")
    for number in sequence_generator([1,2,3,4]):
        print(number)

    print("-> Square Generator")
    for number in square_generator([1,2,3,4,5]):
        print(number)

    print("-> Fibonacci Generator")
    for num in fibonacci_generator():
        print(num)


def sequence_generator(sequence):
    for item in sequence:
        yield item


def square_generator(sequence):
    for item in sequence:
        yield item ** 2


def fibonacci_generator(stop=10):
    current_fib, next_fib = 0, 1
    for _ in range(0, stop):
        fib_num = current_fib
        current_fib, next_fib = (
            next_fib,
            current_fib + next_fib
        )
        yield fib_num


if __name__ == "__main__":
    main()