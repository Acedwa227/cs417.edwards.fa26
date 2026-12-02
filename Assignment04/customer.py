# File: customer.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Represents a customer shopping in the store.

class Customer:
    def __init__(self, name, shopping_cart, wish_list):
        self.name = name
        self.shopping_cart = shopping_cart
        self.wish_list = wish_list
        self.department = None
        self.notifications = []

    def __str__(self):
        return self.name