def main():
    print(average_order("orders.csv", "cold brew"))
    print(average_order("orders.csv", "latte"))
    print(average_order("orders.csv", "chai"))


def average_order(file_name: str, product: str) -> float:
    """Return the average amount of the orders for product.

    The log's header is order_id,customer,product,size,amount.
    """
    file_hndlr = (line for line in open(file_name))
    file_list = (s.rstrip().split(",") for s in file_hndlr)
    cols = next(file_list)
    dict_map = (dict(zip(cols, data)) for data in file_list)

    dict_values = (
        float(dict_line["amount"])
        for dict_line in dict_map
        if dict_line["product"] == product
    )

    final_val = [x for x in dict_values]
    if not final_val:
        return 0.0
    return float(sum(final_val) / len(final_val))

if __name__ == "__main__":
    main()