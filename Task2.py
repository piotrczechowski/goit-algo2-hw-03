import csv
from BTrees.OOBTree import OOBTree
import timeit

#load_products function to read products from a CSV file
def load_products(file_path):
    products = []
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            products.append({
                "ID": int(row["ID"]),
                "Name": row["Name"],
                "Category": row["Category"],
                "Price": float(row["Price"])
            })
    return products
# Load products from the CSV file 

products = load_products("generated_items_data.csv")



def add_item_to_tree(tree, item):
    tree[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"]
    }

def add_item_to_dict(d, item):
    d[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"]
    }


def range_query_tree(tree, min_price, max_price):
   
    return [
        (key, value) for key, value in tree.items() 
        if min_price <= value["Price"] <= max_price
    ]

def range_query_dict(d, min_price, max_price):
    return [
        (key, value) for key, value in d.items()
        if min_price <= value["Price"] <= max_price
    ]


if __name__ == "__main__":
    file_path = "generated_items_data.csv"  # CSV file path
    products = load_products(file_path)

    
    tree = OOBTree()
    d = {}


    for product in products:
        add_item_to_tree(tree, product)
        add_item_to_dict(d, product)


    min_price = 100
    max_price = 500


    tree_time = timeit.timeit(
        lambda: range_query_tree(tree, min_price, max_price),
        number=100
    )

    # Time dict range queries (100 times)
    dict_time = timeit.timeit(
        lambda: range_query_dict(d, min_price, max_price),
        number=100
    )

    # Output results
    print(f"Total range_query time for OOBTree: {tree_time:.6f} seconds")
    print(f"Total range_query time for Dict: {dict_time:.6f} seconds")
