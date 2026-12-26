import unittest
from tool import simulate
class TestDemo(unittest.TestCase):
 def test_buy(self):self.assertEqual(simulate("100",[{"side":"buy","quantity":2,"price":10}])["cash"],"79.98")
 def test_cash(self):self.assertEqual(simulate("10",[{"side":"buy","quantity":2,"price":10}])["receipts"][0]["status"],"rejected")
 def test_sell(self):self.assertEqual(simulate("100",[{"side":"sell","quantity":1,"price":10}])["quantity"],"0")
 def test_turn(self):self.assertEqual(simulate("100",[{"side":"buy","quantity":1,"price":10},{"side":"sell","quantity":1,"price":20}])["cash"],"109.97")
 def test_invalid(self):
  with self.assertRaises(ValueError):simulate("100",[{"side":"buy","quantity":"NaN","price":10}])
