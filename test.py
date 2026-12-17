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


def is_palindrome(num: int) -> bool | int:
    if num // 10 == 0:
        return False
    temp = num
    reversed_num = 0

    while temp != 0:
        reversed_num = (reversed_num * 10) + (temp % 10)
        temp //= 10

    if num == reversed_num:
        return num
    else:
        return False

if __name__ == "__main__":
    main()