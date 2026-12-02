# File: observer.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Handles customer notifications and notification strategies.
#ChatGPT helped with the structure and initial implementation of this class.

from abc import ABC, abstractmethod


class NotificationStrategy(ABC):
    @abstractmethod
    def get_message(self, event, item):
        pass


class NewItemStrategy(NotificationStrategy):
    def get_message(self, event, item):
        if event == "new_item":
            return f"New item available: {item}"
        return None


class PriceReductionStrategy(NotificationStrategy):
    def __init__(self, item_id):
        self.item_id = item_id

    def get_message(self, event, item):
        if event == "price_reduction" and item.item_id == self.item_id:
            return f"Price reduced: {item}"
        return None


class Observer(ABC):
    @abstractmethod
    def update(self, event, item):
        pass


class CustomerObserver(Observer):
    def __init__(self, customer, strategy):
        self.customer = customer
        self.strategy = strategy

    def update(self, event, item):
        message = self.strategy.get_message(event, item)

        if message is not None:
            self.customer.notifications.append(message)