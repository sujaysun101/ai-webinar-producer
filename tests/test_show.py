import unittest,sys; sys.path.insert(0,"tools")
from show import validate,reminders,dropoff
from datetime import datetime
class T(unittest.TestCase):
 def test_over_budget(self):
  s=[{"name":"Intro","minutes":50,"owner":"host"},{"name":"Q and A","minutes":20,"owner":"host"}]
  self.assertTrue(any("over budget" in e for e in validate(s,60)))
 def test_reminders_ordered(self):
  r=reminders(datetime(2026,12,20,17,0)); self.assertLess(r["7d"],r["10m"])
 def test_dropoff(self): self.assertEqual(dropoff(100,90,60),0.4)
if __name__=="__main__": unittest.main()
