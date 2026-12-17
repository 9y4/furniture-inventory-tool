products = []


def add_product():
    name = input("Product name: ").strip()

    if not name:
        print("Name is required.")
        return

    try:
        price = float(input("Price: "))
        if not 0 < price < float("inf"):
            print("Invalid price.")
            return
    except ValueError:
        print("Invalid price.")
        return

    products.append({"name": name, "price": price})
    print("Product added.")


def list_products():
    if not products:
        print("No products found.")

    for i, product in enumerate(products, 1):
        print(i, product["name"], product["price"], "SAR")


def search_product():
    name = input("Search name: ").strip().lower()

    if not name:
        print("Enter a product name.")
        return

    found = False
    for product in products:
        if name in product["name"].lower():
            print(product)
            found = True

    if not found:
        print("Product not found.")


def remove_product():
    if not products:
        print("No products to remove.")
        return

    list_products()

    try:
        number = int(input("Product number: "))

        if 1 <= number <= len(products):
            products.pop(number - 1)
            print("Product removed.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid number.")


def main():
    while True:
        print("\n1. Add")
        print("2. List")
        print("3. Search")
        print("4. Remove")
        print("5. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            list_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            remove_product()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
