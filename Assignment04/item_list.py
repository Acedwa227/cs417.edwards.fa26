# File: item_list.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Manages shopping cart and wish list items.
#ChatGPT helped with the structure and initial implementation of this class.

from abc import ABC, abstractmethod


class ItemList(ABC):
    def __init__(self):
        self._items = []

    def add_item(self, item):
        self._items.append(item)

    def remove_item(self, item):
        if item in self._items:
            self._items.remove(item)

    def items(self):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)

    @abstractmethod
    def get_name(self):
        pass


class ShoppingCart(ItemList):
    def get_name(self):
        return "Shopping Cart"

    def get_total(self):
        return sum(item.price for item in self._items)


class WishList(ItemList):
    def get_name(self):
        return "Wish List"