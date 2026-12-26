import csv
import io
import random
import unittest
from reservoir_rows import sample_rows


class SamplingTests(unittest.TestCase):
    def test_seed_and_input_order(self):
        a = sample_rows(iter(range(100)), 9, random.Random(7))
        b = sample_rows(iter(range(100)), 9, random.Random(7))
        self.assertEqual(a, b)
        self.assertEqual(a, sorted(set(a)))
        self.assertEqual(len(a), 9)

    def test_small_and_zero(self):
        self.assertEqual(sample_rows(iter('ab'), 8, random.Random(0)), ['a', 'b'])
        self.assertEqual(sample_rows(iter('ab'), 0, random.Random(0)), [])

    def test_csv_records_can_span_lines(self):
        reader = csv.reader(io.StringIO('1,"a\nb"\n2,c\n'))
        self.assertEqual(sample_rows(reader, 2, random.Random(3)), [['1','a\nb'], ['2','c']])

    def test_negative_size(self):
        with self.assertRaises(ValueError):
            sample_rows([], -1, random.Random(0))

    def test_each_position_can_be_selected(self):
        self.assertEqual({sample_rows(range(5), 1, random.Random(i))[0] for i in range(50)}, set(range(5)))
