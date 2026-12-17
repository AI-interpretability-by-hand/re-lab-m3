from contextlib import redirect_stdout
from io import StringIO
import unittest
from lab import M3


class ChapterM3(unittest.TestCase):
    def test_experiment(self):
        with redirect_stdout(StringIO()) as result:
            M3()
        self.assertEqual(result.getvalue().splitlines(), [
            'N 1 -0.380 +0.620 0.120 0.000',
            'F 1 +0.620 -0.380 0.120 0.000',
            'Q 1 +0.000 +0.000 0.000 0.120',
        ])


if __name__ == "__main__":
    unittest.main()
