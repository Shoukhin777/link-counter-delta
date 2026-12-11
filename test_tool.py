# Created and owned by Shoukhin.
import unittest
from tool import compare
class Tests(unittest.TestCase):
    def test_bytes(self):
        self.assertEqual(compare({"rx_bytes":100},{"rx_bytes":200},2)["rx_bytes"],{"status":"ok","delta":100,"per_second":50,"bits_per_second":400})
    def test_reset(self):
        self.assertEqual(compare({"tx_errors":8},{"tx_errors":1},1),{"tx_errors":{"status":"reset_or_wrap"}})
    def test_metadata(self):
        self.assertEqual(set(compare({"rx_packets":0,"host":"private"},{"rx_packets":3,"host":"private"},1)),{"rx_packets"})
    def test_missing(self):
        with self.assertRaises(ValueError): compare({"rx_packets":1},{"tx_packets":1},1)
    def test_invalid(self):
        for a,b,t in [(0,1,0),(-1,1,1),(True,1,1),(0,2**64,1),(0,1,float("nan"))]:
            with self.assertRaises(ValueError): compare({"rx_packets":a},{"rx_packets":b},t)
