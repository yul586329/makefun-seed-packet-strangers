import unittest

from main import ENTRY, validate


class EntryTest(unittest.TestCase):
    def test_entry_is_exactly_1000_chars(self):
        self.assertEqual(len(ENTRY), 1000)

    def test_validate_accepts_entry(self):
        self.assertTrue(validate(ENTRY))

    def test_validate_rejects_too_long(self):
        with self.assertRaises(ValueError):
            validate("x" * 1001)

    def test_validate_rejects_empty(self):
        with self.assertRaises(ValueError):
            validate("")

    def test_key_fragments_present(self):
        for fragment in (
            "Seed Packet Second Reading",
            "Day 3, EMBER",
            "Kio",
            "deeppo",
            "Zenbei",
            "3 catalogue and 5 hold",
        ):
            self.assertIn(fragment, ENTRY)


if __name__ == "__main__":
    unittest.main()
