import pytest
from models import FoodItem, Menu, Transaction, PurchaseHistory, Customer


@pytest.fixture
def menu_items():
    burger = FoodItem(1, "Spicy Burger", 8.99, "Entrees", 90)
    soda = FoodItem(2, "Large Soda", 2.49, "Drinks", 70)
    fries = FoodItem(3, "Fries", 3.49, "Sides", 85)
    shake = FoodItem(4, "Chocolate Shake", 4.99, "Drinks", 60)
    return burger, soda, fries, shake


def test_menu_filter_by_category(menu_items):
    _burger, soda, _fries, shake = menu_items
    menu = Menu()
    for item in menu_items:
        menu.add_item(item)

    drinks = menu.filter_by_category("Drinks")
    assert len(drinks) == 2
    assert soda in drinks and shake in drinks


def test_transaction_compute_total_cost(menu_items):
    burger, soda, fries, _shake = menu_items
    alice = Customer(101, "Alice")

    txn = Transaction(5001, alice.get_customer_id())
    txn.add_item(burger)
    txn.add_item(soda)
    txn.add_item(fries)

    total = txn.compute_total_cost()
    expected_total = burger.get_price() + soda.get_price() + fries.get_price()
    assert abs(total - expected_total) < 1e-9


def test_purchase_history_tracks_transactions_per_customer(menu_items):
    burger, soda, fries, _shake = menu_items
    alice = Customer(101, "Alice")

    txn = Transaction(5001, alice.get_customer_id())
    txn.add_item(burger)
    txn.add_item(soda)
    txn.add_item(fries)

    history = PurchaseHistory()
    history.add_record(txn)

    alice_history = history.get_history(alice.get_customer_id())
    assert len(alice_history) == 1
    assert alice_history[0].get_transaction_id() == 5001

    # a second customer with no purchases should have empty history
    bob_history = history.get_history(202)
    assert bob_history == []
