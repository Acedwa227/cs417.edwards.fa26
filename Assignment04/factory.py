# File: factory.py
# Author: Adam Edwards
# Date: 12/01/2026
# Purpose: Creates item lists and store departments.
#ChatGPT helped with the structure and initial implementation of this class.

from abc import ABC, abstractmethod
from item_list import ShoppingCart, WishList
from department import (
    BookDepartment,
    MusicDepartment,
    SoftwareDepartment,
    VideoDepartment
)


class ItemListFactory(ABC):
    @abstractmethod
    def create_shopping_cart(self):
        pass

    @abstractmethod
    def create_wish_list(self):
        pass


class StoreItemListFactory(ItemListFactory):
    def create_shopping_cart(self):
        return ShoppingCart()

    def create_wish_list(self):
        return WishList()


class DepartmentFactory(ABC):
    @abstractmethod
    def create_department(self, department_id):
        pass


class BookDepartmentFactory(DepartmentFactory):
    def create_department(self, department_id):
        return BookDepartment("Books", department_id)


class MusicDepartmentFactory(DepartmentFactory):
    def create_department(self, department_id):
        return MusicDepartment("Music", department_id)


class SoftwareDepartmentFactory(DepartmentFactory):
    def create_department(self, department_id):
        return SoftwareDepartment("Software", department_id)


class VideoDepartmentFactory(DepartmentFactory):
    def create_department(self, department_id):
        return VideoDepartment("Video", department_id)