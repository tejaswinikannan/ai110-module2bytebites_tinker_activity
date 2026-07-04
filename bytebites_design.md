## UML Class Diagram

```mermaid
classDiagram
    class Customer {
        -customerId: int
        -name: String
        +getCustomerId() int
        +getName() String
    }

    class PurchaseHistory {
        -transactionId: int
        -customerId: int
        +addRecord(t: Transaction) void
        +getHistory(customerId: int) List~Transaction~
    }

    class Transaction {
        -transactionId: int
        -customerId: int
        -items: List~FoodItem~
        +addItem(item: FoodItem) void
        +computeTotalCost() double
    }

    class FoodItem {
        -itemId: int
        -name: String
        -price: double
        -category: String
        -popularity: int
        +getItemId() int
        +getPrice() double
    }

    Customer "1" --> "0..*" PurchaseHistory : has
    PurchaseHistory "0..*" --> "1" Transaction : records
    Transaction "1" o-- "1..*" FoodItem : contains
```

Relationship notes:
- **Customer → PurchaseHistory (1 to 0..\*)** — each customer has unique identity (`customerId`), but can accumulate many purchase history entries over time.
- **PurchaseHistory → Transaction (0..\* to 1)** — each history entry records exactly one past transaction; the same customer's history holds multiple such entries.
- **Transaction ◇→ FoodItem (1 to 1..\*)** — a single transaction aggregates one or more food items and computes its total cost from them.
