
# File: main.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Provides the store's console interface.
#ChatGPT helped with the implementation of the console interface.

from store import Store
from customer import Customer
from item import Item, ProductBundle
from factory import (
    BookDepartmentFactory,
    MusicDepartmentFactory,
    SoftwareDepartmentFactory,
    VideoDepartmentFactory
)
from observer import (
    CustomerObserver,
    NewItemStrategy,
    PriceReductionStrategy
)


def setup_store():
    store = Store("Online Store")

    books = BookDepartmentFactory().create_department(1)
    music = MusicDepartmentFactory().create_department(2)
    software = SoftwareDepartmentFactory().create_department(3)
    video = VideoDepartmentFactory().create_department(4)

    books.add_item(Item("Python Book", 101, 1, 29.99))
    books.add_item(Item("C++ Book", 102, 1, 39.99))

    music.add_item(Item("Rock Album", 201, 2, 14.99))
    music.add_item(Item("Jazz Album", 202, 2, 12.99))

    software.add_item(Item("Photo Editor", 301, 3, 49.99))
    software.add_item(Item("Text Editor", 302, 3, 19.99))

    video.add_item(Item("Action Movie", 401, 4, 19.99))
    video.add_item(Item("Comedy Movie", 402, 4, 14.99))

    bundle = ProductBundle("Programming Book Bundle", 103, 1)

    for item in books:
        bundle.add_item(item)

    books.add_item(bundle)

    store.add_department(books)
    store.add_department(music)
    store.add_department(software)
    store.add_department(video)

    return store


def display_items(items):
    for item in items:
        print(f"{item.item_id}. {item}")


def select_item(items):
    display_items(items)
    choice = input("Enter item ID: ")

    for item in items:
        if str(item.item_id) == choice:
            return item

    print("Invalid item ID.")
    return None


def select_department(store, customer):
    for department in store:
        print(f"{department.department_id}. {department.name}")

    choice = input("Select department: ")

    for department in store:
        if str(department.department_id) == choice:
            department.enter(customer)
            print(f"Entered {department.name}.")
            return

    print("Invalid department.")


def display_menu():
    print("\n1. Select department")
    print("2. View department items")
    print("3. Add item to shopping cart")
    print("4. Remove item from shopping cart")
    print("5. View shopping cart")
    print("6. Add item to wish list")
    print("7. Remove item from wish list")
    print("8. View wish list")
    print("9. Subscribe to new items")
    print("10. Subscribe to price reductions")
    print("11. View notifications")
    print("12. Simulate new item")
    print("13. Simulate price reduction")
    print("0. Checkout and exit")


def main():
    store = setup_store()

    print(f"Welcome to {store.name}")
    name = input("Enter your name: ")

    customer = Customer(
        name,
        store.get_shopping_cart(),
        store.get_wish_list()
    )

    store.enter(customer)

    while True:
        display_menu()
        choice = input("Select an option: ")

        department = customer.department

        if choice == "1":
            select_department(store, customer)

        elif choice in ("2", "3", "6", "9", "10", "12", "13"):
            if department is None:
                print("Select a department first.")
                continue

            if choice == "2":
                display_items(department.items())

            elif choice == "3":
                item = select_item(department.items())

                if item is not None:
                    customer.shopping_cart.add_item(item)
                    print("Item added to shopping cart.")

            elif choice == "6":
                item = select_item(department.items())

                if item is not None:
                    customer.wish_list.add_item(item)
                    print("Item added to wish list.")

            elif choice == "9":
                observer = CustomerObserver(
                    customer, NewItemStrategy()
                )

                department.add_observer(observer)
                print("Subscribed to new items.")

            elif choice == "10":
                item = select_item(department.items())

                if item is not None:
                    observer = CustomerObserver(
                        customer,
                        PriceReductionStrategy(item.item_id)
                    )

                    department.add_observer(observer)
                    print("Subscribed to price reductions.")

            elif choice == "12":
                try:
                    name = input("Enter item name: ")
                    item_id = int(input("Enter item ID: "))
                    price = float(input("Enter price: "))

                    if price < 0:
                        print("Invalid price.")
                        continue

                    if any(item.item_id == item_id
                           for d in store for item in d):
                        print("Item ID already exists.")
                        continue

                    department.add_item(
                        Item(
                            name,
                            item_id,
                            department.department_id,
                            price
                        )
                    )

                    print("New item added.")

                except ValueError:
                    print("Invalid input.")

            elif choice == "13":
                item = select_item(department.items())

                if item is not None:
                    try:
                        price = float(input("Enter new price: "))

                        if department.reduce_price(
                            item.item_id, price
                        ):
                            print("Price reduced.")
                        else:
                            print("Invalid price reduction.")

                    except ValueError:
                        print("Invalid price.")

        elif choice == "4":
            item = select_item(customer.shopping_cart.items())

            if item is not None:
                customer.shopping_cart.remove_item(item)
                print("Item removed.")

        elif choice == "5":
            print("\nShopping Cart")
            display_items(customer.shopping_cart)
            print(
                f"Total: ${customer.shopping_cart.get_total():.2f}"
            )

        elif choice == "7":
            item = select_item(customer.wish_list.items())

            if item is not None:
                customer.wish_list.remove_item(item)
                print("Item removed.")

        elif choice == "8":
            print("\nWish List")
            display_items(customer.wish_list)

        elif choice == "11":
            if not customer.notifications:
                print("No notifications.")
            else:
                for notification in customer.notifications:
                    print(notification)

        elif choice == "0":
            total = store.exit(customer)
            print(f"Checkout total: ${total:.2f}")
            print(f"Thank you for shopping, {customer.name}.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
