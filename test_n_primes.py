import unittest
from n_primes import generate_n_primes, is_prime

class TestNPrimes(unittest.TestCase):
    def test_is_prime(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertFalse(is_prime(4))
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(29))

    def test_generate_n_primes(self):
        self.assertEqual(generate_n_primes(0), [])
        self.assertEqual(generate_n_primes(1), [2])
        self.assertEqual(generate_n_primes(5), [2, 3, 5, 7, 11])
        self.assertEqual(generate_n_primes(10), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

if __name__ == '__main__':
    unittest.main()
