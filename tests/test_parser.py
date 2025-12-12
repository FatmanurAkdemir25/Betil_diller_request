import unittest
from parser import parse_log_line
from datetime import datetime


class TestParser(unittest.TestCase):

    def test_parse_log_line_valid(self):
        line = "[2025-12-09 14:23:15] INFO (user_id=12, post_id=34): test mesajı"
        rec = parse_log_line(line)

        self.assertIsNotNone(rec)
        self.assertEqual(rec.level, "INFO")
        self.assertEqual(rec.user_id, 12)
        self.assertEqual(rec.post_id, 34)
        self.assertEqual(rec.message, "test mesajı")
        self.assertIsInstance(rec.timestamp, datetime)

    def test_parse_log_line_invalid(self):
        rec = parse_log_line("bozuk satır")
        self.assertIsNone(rec)


if __name__ == "__main__":
    unittest.main()
