"""Tests for progress reporting without consuming the input."""
from contextlib import redirect_stdout
from io import StringIO
from unittest import TestCase

from falksgeo.display import PercentDisplay


class TestPercentDisplay(TestCase):
    def test_generator_with_count(self):
        items = (i for i in range(2))
        output = StringIO()
        with redirect_stdout(output):
            progress = PercentDisplay(items, count=2)
            self.assertEqual(next(items), 0)
            progress.inc()
            self.assertEqual(next(items), 1)
            progress.inc()
        self.assertEqual(output.getvalue(), '0%\r50%\r100%\r')

    def test_iterator_without_count(self):
        items = iter([1, 2])
        with self.assertRaisesRegex(TypeError, 'count'):
            PercentDisplay(items)
        self.assertEqual(next(items), 1)

    def test_sized_collection_and_explicit_count(self):
        for items, count in [([1, 2], None), (None, 2), (iter([1, 2]), 2)]:
            with self.subTest(items=items), redirect_stdout(StringIO()) as output:
                progress = PercentDisplay(items, count=count)
                progress.inc()
                self.assertEqual(output.getvalue(), '0%\r50%\r')

    def test_empty_input(self):
        with redirect_stdout(StringIO()) as output:
            PercentDisplay(iter([]), count=0)
        self.assertEqual(output.getvalue(), '100%\r')
