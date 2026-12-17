def main():
    csv_gen = csv_reader("main.py")
    row_count = 0

    for row in csv_gen:
        row_count += 1

    print(f"Row count is {row_count}")

    gen = ()


def csv_reader(file_name: str):
    for row in open(file_name, "r"):
        yield row


def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

if __name__ == "__main__":
    main()