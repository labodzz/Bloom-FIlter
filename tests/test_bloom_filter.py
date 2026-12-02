import unittest

from bloom_filter import BloomFilter


class BloomFilterTests(unittest.TestCase):
    def test_inserted_values_are_never_negative(self):
        bloom = BloomFilter(101, 4)
        values = ["jabuka", "", "čokolada", "jabuka", "123"]
        for value in values:
            bloom.add(value)
        for value in values:
            self.assertTrue(bloom.might_contain(value))

    def test_empty_filter_rejects_values(self):
        self.assertFalse(BloomFilter(10, 3).might_contain("jabuka"))

    def test_false_positive_is_possible(self):
        bloom = BloomFilter(1, 3)
        bloom.add("jabuka")
        self.assertTrue(bloom.might_contain("nikad dodano"))

    def test_non_byte_aligned_size_and_positions(self):
        bloom = BloomFilter(9, 3)
        bloom.add("test")
        self.assertEqual(len(bloom.bit_string()), 9)
        self.assertTrue(all(0 <= p < 9 for p in bloom.positions("test")))
        self.assertTrue(bloom.might_contain("test"))

    def test_invalid_parameters_and_input(self):
        for size, count in [(0, 1), (1, 0), (-1, 3), (1.5, 2), (True, 1)]:
            with self.assertRaises(ValueError):
                BloomFilter(size, count)
        with self.assertRaises(TypeError):
            BloomFilter(8, 2).add(42)


if __name__ == "__main__":
    unittest.main()
