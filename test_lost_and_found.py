"""Automated tests for the Campus Lost & Found Management System.
Run with:  python test_lost_and_found.py
"""
import os
import shutil
import tempfile
import unittest

import lost_and_found as lf

SAMPLE = """item_id,item,category,location,status
LF101,Black Wallet,Personal,Library,Claimed
LF102,Scientific Calculator,Academic,PLH Block,Unclaimed
LF103,USB Drive,Electronics,Hostel Block B,Unclaimed
LF104,Notebook,Academic,Academic Block,Claimed
"""


class LostFoundTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        lf.FILE = os.path.join(self.folder, "test_data.csv")
        with open(lf.FILE, "w", newline="") as f:
            f.write(SAMPLE)

    def tearDown(self):
        shutil.rmtree(self.folder)

    def test_01_add_valid_item(self):
        ok, result = lf.add_item("Keys", "Personal", "Cafeteria")
        self.assertTrue(ok)
        self.assertEqual(result, "LF105")
        self.assertEqual(len(lf.load_items()), 5)

    def test_02_search_keyword_found(self):
        matches = lf.search_items("calculator")
        self.assertEqual([m["item_id"] for m in matches], ["LF102"])

    def test_03_search_keyword_not_found(self):
        self.assertEqual(lf.search_items("xyz123"), [])

    def test_04_blank_item_name_rejected(self):
        ok, _ = lf.add_item("   ", "Personal", "Library")
        self.assertFalse(ok)
        self.assertEqual(len(lf.load_items()), 4)

    def test_05_update_status(self):
        ok, _ = lf.update_status("LF102", "Claimed")
        self.assertTrue(ok)
        status = [r for r in lf.load_items() if r["item_id"] == "LF102"][0]["status"]
        self.assertEqual(status, "Claimed")

    def test_06_invalid_category_rejected(self):
        ok, _ = lf.add_item("Umbrella", "Furniture", "Library")
        self.assertFalse(ok)

    def test_07_update_unknown_id(self):
        ok, _ = lf.update_status("LF999", "Claimed")
        self.assertFalse(ok)

    def test_08_invalid_status_rejected(self):
        ok, _ = lf.update_status("LF102", "Lost")
        self.assertFalse(ok)

    def test_09_search_is_case_insensitive(self):
        self.assertEqual(len(lf.search_items("  CALCULATOR ")), 1)

    def test_10_filter_by_category(self):
        keys = lf.SEARCH_FIELDS["3"][1]
        ids = [m["item_id"] for m in lf.search_items("academic", keys)]
        self.assertEqual(ids, ["LF102", "LF104"])

    def test_11_blank_search_returns_nothing(self):
        self.assertEqual(lf.search_items("   "), [])

    def test_12_missing_file_handled(self):
        os.remove(lf.FILE)
        self.assertEqual(lf.load_items(), [])
        ok, result = lf.add_item("Earphones", "Electronics", "Gym")
        self.assertTrue(ok)
        self.assertEqual(result, "LF101")

    def test_13_ids_are_unique(self):
        _, a = lf.add_item("Pen", "Academic", "PLH Block")
        _, b = lf.add_item("Bottle", "Personal", "Gym")
        self.assertNotEqual(a, b)


if __name__ == "__main__":
    unittest.main(verbosity=2)
