
# File: test_store.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Tests the shopping system backend.
## ChatGPT helped with the implementation of the test cases.

import unittest

from store import Store
from customer import Customer
from item import Item, ProductBundle
from item_list import ShoppingCart, WishList
from factory import (
    StoreItemListFactory,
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


class TestStore(unittest.TestCase):

    def setUp(self):
        Store._instance = None
        self.store = Store("Test Store")
        self.books = BookDepartmentFactory().create_department(1)
        self.store.add_department(self.books)

        self.customer = Customer(
            "Test Customer",
            self.store.get_shopping_cart(),
            self.store.get_wish_list()
        )

        self.item = Item("Python Book", 101, 1, 29.99)
        self.books.add_item(self.item)

    def test_singleton(self):
        self.assertIs(self.store, Store())

    def test_abstract_factory(self):
        factory = StoreItemListFactory()

        self.assertIsInstance(
            factory.create_shopping_cart(), ShoppingCart
        )
        self.assertIsInstance(
            factory.create_wish_list(), WishList
        )

    def test_factory_method(self):
        factories = [
            BookDepartmentFactory(),
            MusicDepartmentFactory(),
            SoftwareDepartmentFactory(),
            VideoDepartmentFactory()
        ]

        expected = ["Books", "Music", "Software", "Video"]

        for factory, name in zip(factories, expected):
            department = factory.create_department(1)
            self.assertEqual(department.get_type(), name)

    def test_customer_enter(self):
        self.store.enter(self.customer)
        self.assertIn(self.customer, self.store.customers())

    def test_customer_checkout(self):
        self.store.enter(self.customer)
        self.books.enter(self.customer)
        self.customer.shopping_cart.add_item(self.item)

        total = self.store.exit(self.customer)

        self.assertAlmostEqual(total, 29.99)
        self.assertNotIn(self.customer, self.store.customers())
        self.assertNotIn(self.customer, self.books.customers())
        self.assertIsNone(self.customer.department)
        self.assertEqual(len(self.customer.shopping_cart.items()), 0)

    def test_department_transfer(self):
        music = MusicDepartmentFactory().create_department(2)

        self.books.enter(self.customer)
        music.enter(self.customer)

        self.assertNotIn(self.customer, self.books.customers())
        self.assertIn(self.customer, music.customers())
        self.assertIs(self.customer.department, music)

    def test_shopping_cart(self):
        cart = self.customer.shopping_cart
        cart.add_item(self.item)

        self.assertIn(self.item, cart.items())
        self.assertAlmostEqual(cart.get_total(), 29.99)

        cart.remove_item(self.item)
        self.assertEqual(len(cart.items()), 0)

    def test_wish_list(self):
        wish_list = self.customer.wish_list
        wish_list.add_item(self.item)

        self.assertIn(self.item, wish_list.items())

        wish_list.remove_item(self.item)
        self.assertEqual(len(wish_list.items()), 0)

    def test_iterator(self):
        self.assertEqual(list(self.store), [self.books])
        self.assertEqual(list(self.books), [self.item])

        self.customer.shopping_cart.add_item(self.item)

        self.assertEqual(
            list(self.customer.shopping_cart), [self.item]
        )

    def test_new_item_notification(self):
        observer = CustomerObserver(
            self.customer, NewItemStrategy()
        )
        self.books.add_observer(observer)

        new_item = Item("C++ Book", 102, 1, 39.99)
        self.books.add_item(new_item)

        self.assertEqual(
            self.customer.notifications,
            ["New item available: C++ Book - $39.99"]
        )

    def test_price_reduction_notification(self):
        observer = CustomerObserver(
            self.customer, PriceReductionStrategy(101)
        )
        self.books.add_observer(observer)

        self.assertTrue(self.books.reduce_price(101, 19.99))

        self.assertEqual(
            self.customer.notifications,
            ["Price reduced: Python Book - $19.99"]
        )

    def test_invalid_price_reduction(self):
        self.assertFalse(self.books.reduce_price(101, 39.99))
        self.assertFalse(self.books.reduce_price(101, -5.00))
        self.assertAlmostEqual(self.item.price, 29.99)

    def test_notification_filter(self):
        observer = CustomerObserver(
            self.customer, PriceReductionStrategy(101)
        )
        self.books.add_observer(observer)

        self.books.add_item(Item("C++ Book", 102, 1, 39.99))
        self.books.reduce_price(102, 29.99)

        self.assertEqual(self.customer.notifications, [])

    def test_composite_bundle(self):
        bundle = ProductBundle("Book Bundle", 103, 1)

        bundle.add_item(self.item)
        bundle.add_item(Item("C++ Book", 102, 1, 39.99))

        self.assertAlmostEqual(bundle.price, 69.98)

        self.customer.shopping_cart.add_item(bundle)

        self.assertAlmostEqual(
            self.customer.shopping_cart.get_total(), 69.98
        )

    def test_bundle_department_restriction(self):
        bundle = ProductBundle("Book Bundle", 103, 1)
        music = Item("Rock Album", 201, 2, 14.99)

        with self.assertRaises(ValueError):
            bundle.add_item(music)


if __name__ == "__main__":
    unittest.main(verbosity=2)
