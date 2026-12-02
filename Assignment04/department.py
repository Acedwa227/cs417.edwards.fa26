# File: department.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Manages store departments, items, and customers.
#ChatGPT helped with the structure and initial implementation of this class.

from abc import ABC, abstractmethod
from item import Item


class Department(ABC):
    def __init__(self, name, department_id):
        self.name = name
        self.department_id = department_id
        self._items = []
        self._customers = []
        self._observers = []

    def enter(self, customer):
        if customer.department is not None:
            customer.department.exit(customer)

        self._customers.append(customer)
        customer.department = self

    def exit(self, customer):
        if customer in self._customers:
            self._customers.remove(customer)
            customer.department = None

    def customers(self):
        return list(self._customers)

    def items(self):
        return list(self._items)

    def add_item(self, item):
        self._items.append(item)
        self.notify_observers("new_item", item)

    def reduce_price(self, item_id, new_price):
        for item in self._items:
            if isinstance(item, Item) and item.item_id == item_id:
                if 0 <= new_price < item.price:
                    item.price = new_price
                    self.notify_observers("price_reduction", item)
                    return True

        return False

    def add_observer(self, observer):
        self._observers.append(observer)

    def remove_observer(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify_observers(self, event, item):
        for observer in self._observers:
            observer.update(event, item)

    def __iter__(self):
        return iter(self._items)

    @abstractmethod
    def get_type(self):
        pass


class BookDepartment(Department):
    def get_type(self):
        return "Books"


class MusicDepartment(Department):
    def get_type(self):
        return "Music"


class SoftwareDepartment(Department):
    def get_type(self):
        return "Software"


class VideoDepartment(Department):
    def get_type(self):
        return "Video"