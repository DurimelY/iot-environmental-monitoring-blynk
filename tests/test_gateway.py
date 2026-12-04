import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'examples'))
from gateway import parse_line, window_means


class GatewayTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_line('2000;20.5;51;20.4'), (2000,20.5,51.0,20.4))
        self.assertEqual(parse_line('2000;20.5;51'), (2000,20.5,51.0))

    def test_invalid(self):
        for line in ('header', '2000;nan;51', '2000;20;101', '2000;20;51;-127'):
            self.assertIsNone(parse_line(line))

    def test_average(self):
        self.assertEqual(window_means([(0,20,50),(2000,22,52)]), (21.0,51))


if __name__ == '__main__':
    unittest.main()
