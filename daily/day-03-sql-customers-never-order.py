"""
Day 3 - SQL: Customers Who Never Order (LEFT JOIN)

Problem:
    Two tables:
      customers(id, name)
      orders(id, customer_id)
    Find the names of customers who have never placed an order.

Idea:
    LEFT JOIN keeps every customer, even when there is no matching
    order. For those customers, the order columns come back as NULL.
    So "never ordered" simply means: order id IS NULL.

    Think of it as a class list checked against a present list.
    Everyone on the class list stays; anyone with no match in the
    present list was absent.

SQL:
    SELECT c.name
    FROM customers AS c
    LEFT JOIN orders AS o
        ON o.customer_id = c.id
    WHERE o.id IS NULL
    ORDER BY c.name;

Note:
    An INNER JOIN would drop customers with no orders, which is
    the opposite of what we want. The runnable test below uses
    Python's built-in sqlite3, so no database setup is needed.
"""

import sqlite3

QUERY = """
SELECT c.name
FROM customers AS c
LEFT JOIN orders AS o
    ON o.customer_id = c.id
WHERE o.id IS NULL
ORDER BY c.name
"""


def customers_who_never_order(customers, orders):
    """Run the SQL above on small in-memory tables and return names."""
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE customers (id INTEGER, name TEXT)")
        conn.execute("CREATE TABLE orders (id INTEGER, customer_id INTEGER)")
        conn.executemany("INSERT INTO customers VALUES (?, ?)", customers)
        conn.executemany("INSERT INTO orders VALUES (?, ?)", orders)
        return [row[0] for row in conn.execute(QUERY)]
    finally:
        conn.close()


if __name__ == "__main__":
    customers = [(1, "Asha"), (2, "Bilal"), (3, "Charan"), (4, "Divya")]
    orders = [(101, 1), (102, 3), (103, 1)]  # Asha and Charan ordered

    assert customers_who_never_order(customers, orders) == ["Bilal", "Divya"]
    assert customers_who_never_order(customers, []) == [
        "Asha",
        "Bilal",
        "Charan",
        "Divya",
    ]
    assert customers_who_never_order([], orders) == []
    print("All tests passed:", customers_who_never_order(customers, orders))
