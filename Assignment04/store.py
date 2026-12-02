# File: store.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Manages the store, departments, and customer transactions.
#ChatGPT helped with the structure and initial implementation of this class.

from factory import StoreItemListFactory


class Store:
    _instance = None

    def __new__(cls, name="Online Store"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, name="Online Store"):
        if hasattr(self, "_initialized"):
            return

        self.name = name
        self._departments = []
        self._customers = []
        self._factory = StoreItemListFactory()
        self._initialized = True

    def enter(self, customer):
        if customer not in self._customers:
            self._customers.append(customer)

    def exit(self, customer):
        if customer not in self._customers:
            return None

        total = customer.shopping_cart.get_total()

        if customer.department is not None:
            customer.department.exit(customer)

        self._customers.remove(customer)
        customer.shopping_cart = self.get_shopping_cart()

        return total

    def get_shopping_cart(self):
        return self._factory.create_shopping_cart()

    def get_wish_list(self):
        return self._factory.create_wish_list()

    def customers(self):
        return list(self._customers)

    def departments(self):
        return list(self._departments)

    def add_department(self, department):
        self._departments.append(department)

    def __iter__(self):
        return iter(self._departments)