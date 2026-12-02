import unittest

from text_toolkit.core import TextProcessor


class AnalyzeTests(unittest.TestCase):
    def test_counts_unicode_words_and_characters_without_line_endings(self):
        stats = TextProcessor.analyze(["Xin  chào!\n", "xin Python"], top_n=2)

        self.assertEqual(stats.lines, 2)
        self.assertEqual(stats.words, 4)
        self.assertEqual(stats.characters, len("Xin  chào!") + len("xin Python"))
        self.assertEqual(stats.top_words, (("xin", 2), ("chào", 1)))

    def test_empty_input_and_zero_top_n(self):
        stats = TextProcessor.analyze([], top_n=0)

        self.assertEqual((stats.lines, stats.words, stats.characters), (0, 0, 0))
        self.assertEqual(stats.top_words, ())

    def test_negative_top_n_is_rejected(self):
        with self.assertRaises(ValueError):
            TextProcessor.analyze([], top_n=-1)


class CleanTests(unittest.TestCase):
    def test_normalizes_unicode_and_spaces_preserving_line_endings(self):
        lines = ["  cafe\u0301\t  sữa  \r\n", "   \n", "cuối"]

        self.assertEqual(
            list(TextProcessor.clean_lines(lines)),
            ["café sữa\r\n", "\n", "cuối"],
        )


class ExtractTests(unittest.TestCase):
    def test_extracts_unique_emails_case_insensitively(self):
        lines = [
            "Liên hệ A.N@example.com hoặc a.n@example.com. Dùng dấu chấm.",
            "Sai: user@@example.com",
        ]

        self.assertEqual(
            TextProcessor.extract_emails(lines),
            ["A.N@example.com"],
        )

    def test_normalizes_and_deduplicates_vietnamese_phones(self):
        lines = [
            "Gọi 0912 345 678 hoặc +84 912-345-678.",
            "Số quá ngắn: 0123.",
        ]

        self.assertEqual(
            TextProcessor.extract_phones(lines),
            ["+84912345678"],
        )


if __name__ == "__main__":
    unittest.main()
