# File: item.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Represents individual items and product bundles.
#ChatGPT helped with the structure and initial implementation of this class.

from abc import ABC, abstractmethod


class Product(ABC):
    @property
    @abstractmethod
    def price(self):
        pass


class Item(Product):
    def __init__(self, name, item_id, department_id, price):
        self.name = name
        self.item_id = item_id
        self.department_id = department_id
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, new_price):
        self._price = new_price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"


class ProductBundle(Product):
    def __init__(self, name, item_id, department_id):
        self.name = name
        self.item_id = item_id
        self.department_id = department_id
        self._items = []

    def add_item(self, item):
        if item.department_id != self.department_id:
            raise ValueError("Item must be from the same department.")

        self._items.append(item)

    def remove_item(self, item):
        if item in self._items:
            self._items.remove(item)

    @property
    def price(self):
        return sum(item.price for item in self._items)

    def __iter__(self):
        return iter(self._items)

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"