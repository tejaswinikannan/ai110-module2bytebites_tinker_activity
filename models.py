# FoodItem: a single menu item (price, category, popularity) that can be added to a Transaction.
# Menu: the full collection of FoodItems, filterable by category.
# Transaction: one purchase event for a customer; aggregates FoodItems and computes total cost.
# PurchaseHistory: store of past Transactions, queryable by customer id.
# Customer: identifies who made purchases, referenced by PurchaseHistory and Transaction.

from typing import List


class FoodItem:
    def __init__(self, item_id: int, name: str, price: float, category: str, popularity: int):
        self._item_id = item_id
        self._name = name
        self._price = price
        self._category = category
        self._popularity = popularity

    def get_item_id(self) -> int:
        return self._item_id

    def get_price(self) -> float:
        return self._price

    def get_category(self) -> str:
        return self._category


class Menu:
    def __init__(self):
        self._items: List[FoodItem] = []

    def add_item(self, item: FoodItem) -> None:
        self._items.append(item)

    def get_all_items(self) -> List[FoodItem]:
        return list(self._items)

    def filter_by_category(self, category: str) -> List[FoodItem]:
        return [item for item in self._items if item.get_category() == category]


class Transaction:
    def __init__(self, transaction_id: int, customer_id: int):
        self._transaction_id = transaction_id
        self._customer_id = customer_id
        self._items: List[FoodItem] = []

    def add_item(self, item: FoodItem) -> None:
        self._items.append(item)

    def compute_total_cost(self) -> float:
        return sum(item.get_price() for item in self._items)

    def get_transaction_id(self) -> int:
        return self._transaction_id

    def get_customer_id(self) -> int:
        return self._customer_id


class PurchaseHistory:
    def __init__(self):
        self._records: List[Transaction] = []

    def add_record(self, t: Transaction) -> None:
        self._records.append(t)

    def get_history(self, customer_id: int) -> List[Transaction]:
        return [t for t in self._records if t.get_customer_id() == customer_id]


class Customer:
    def __init__(self, customer_id: int, name: str):
        self._customer_id = customer_id
        self._name = name

    def get_customer_id(self) -> int:
        return self._customer_id

    def get_name(self) -> str:
        return self._name
