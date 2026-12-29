"""Tests for normalise.py. Run with: python -m unittest -v"""
import unittest

from normalise import TOTALS_FLAT, TOTALS_NORMALISED, build_flat, migrate, totals


class TestNormalisation(unittest.TestCase):
    def test_same_totals_after_migration(self):
        flat = build_flat()
        normalised = migrate(build_flat())
        self.assertEqual(totals(flat, TOTALS_FLAT), totals(normalised, TOTALS_NORMALISED))

    def test_no_duplicate_customers(self):
        conn = migrate(build_flat())
        rows = conn.execute("SELECT name, COUNT(*) FROM customers GROUP BY name").fetchall()
        self.assertTrue(all(count == 1 for _, count in rows))
        self.assertEqual(len(rows), 3)

    def test_products_deduplicated(self):
        conn = migrate(build_flat())
        rows = conn.execute("SELECT name FROM products ORDER BY name").fetchall()
        self.assertEqual([r[0] for r in rows], ["Keyboard", "Laptop", "Mouse"])

    def test_order_lines_link_orders_and_products(self):
        conn = migrate(build_flat())
        count = conn.execute("SELECT COUNT(*) FROM order_lines").fetchone()[0]
        self.assertEqual(count, 4)


if __name__ == "__main__":
    unittest.main()
