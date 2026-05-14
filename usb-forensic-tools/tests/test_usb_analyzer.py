import unittest
from src.forensics.usb_analyzer import UsbAnalyzer

class TestUsbAnalyzer(unittest.TestCase):

    def setUp(self):
        self.analyzer = UsbAnalyzer()

    def test_initialization(self):
        self.assertIsNotNone(self.analyzer)

    # Add more tests as needed

if __name__ == '__main__':
    unittest.main()