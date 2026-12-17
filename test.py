def main():
    # csv_gen = csv_reader("main.py")
    # row_count = 0
    # for row in csv_gen:
    #     row_count += 1
    # print(f"Row count is {row_count}")

    file_parser()


def csv_reader(file_name: str):
    for row in open(file_name, "r"):
        yield row


def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1


def is_palindrome(num: int) -> bool:
    if num // 10 == 0:
        return False
    temp = num
    reversed_num = 0
    while temp != 0:
        reversed_num = (reversed_num * 10) + (temp % 10)
        temp //= 10
    if num == reversed_num:
        return True
    else:
        return False


def infinite_palindromes(num: int):
    num = 0
    while True:
        if is_palindrome(num):
            i = (yield num)
            if i is not None:
                num = i
        num += 1


def file_parser():
    file_name = "file.csv"
    lines = (line for line in open(file_name))
    list_line = (s.rstrip().split(",") for s in lines)
    cols = next(list_line)

    company_dicts = (dict(zip(cols, data)) for data in list_line)

    funding = (
        int(company_dict["raisedAmt"])
        for company_dict in company_dicts
        if company_dict["round"] == 'a'
    )

    total_series_a = sum(funding)
    print(f"Total series A fundraising: ${total_series_a}")


if __name__ == "__main__":
    main()