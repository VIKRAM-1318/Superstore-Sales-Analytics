"""SQLite verification tests for SQL/superstore_analytics.sql."""

from __future__ import annotations

import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL_PATH = ROOT / "SQL" / "superstore_analytics.sql"


def _load_queries() -> list[str]:
    raw = SQL_PATH.read_text(encoding="utf-8")
    # Strip single-line comments before splitting statements
    cleaned = "\n".join(line for line in raw.splitlines() if not line.lstrip().startswith("--"))
    return [stmt.strip() for stmt in cleaned.split(";") if stmt.strip()]


def test_ddl_and_core_queries_execute_in_sqlite() -> None:
    statements = _load_queries()
    ddl = statements[0]
    assert ddl.upper().startswith("CREATE TABLE SAMPLE_SUPERSTORE")

    conn = sqlite3.connect(":memory:")
    conn.execute(ddl)
    conn.executemany(
        """
        INSERT INTO sample_superstore (
            row_id, order_id, order_date, ship_date, ship_mode,
            customer_id, customer_name, segment, country, city, state,
            postal_code, region, product_id, category, subcategory,
            product_name, sales, quantity, discount, profit
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (1, "ORD-1", "2017-01-10", "2017-01-12", "Standard Class", "C-1", "A", "Consumer", "United States", "Los Angeles", "California", "90001", "West", "P-1", "Technology", "Phones", "Phone X", 500.00, 2, 0.00, 100.00),
            (2, "ORD-2", "2017-01-11", "2017-01-13", "Second Class", "C-2", "B", "Corporate", "United States", "Houston", "Texas", "77001", "Central", "P-2", "Furniture", "Tables", "Table Y", 200.00, 1, 0.40, -50.00),
        ],
    )

    # Execute KPI, regional, top states, loss states, category, subcategory, and discount queries
    # (Skip the final DATEDIFF query which uses T-SQL/Snowflake DATEDIFF(day, ...) syntax)
    for stmt in statements[1:-1]:
        rows = conn.execute(stmt).fetchall()
        assert isinstance(rows, list)

    kpi = conn.execute(statements[1]).fetchone()
    assert kpi[0] == 700.0  # total_sales
    assert kpi[1] == 50.0   # total_profit
    assert kpi[3] == 2      # total_orders
    conn.close()


def test_zero_sales_nullif_prevents_division_error() -> None:
    statements = _load_queries()
    conn = sqlite3.connect(":memory:")
    conn.execute(statements[0])
    conn.execute(
        """
        INSERT INTO sample_superstore (
            row_id, order_id, order_date, ship_date, ship_mode,
            customer_id, customer_name, segment, country, city, state,
            postal_code, region, product_id, category, subcategory,
            product_name, sales, quantity, discount, profit
        ) VALUES (1, 'ORD-0', '2017-01-01', '2017-01-02', 'Standard Class', 'C-0', 'Zero', 'Consumer', 'United States', 'Austin', 'Texas', '78701', 'Central', 'P-0', 'Furniture', 'Tables', 'Sample', 0.00, 1, 0.00, 0.00)
        """
    )
    kpi = conn.execute(statements[1]).fetchone()
    assert kpi[2] is None  # NULLIF prevents ZeroDivisionError
    conn.close()
