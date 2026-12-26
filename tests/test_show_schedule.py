
import unittest,sys; sys.path.insert(0,"tools")
from show_schedule import Segment, validate_show, reminder_times
class T(unittest.TestCase):
 def test_validate(self):
  ok=[Segment("intro",0,10),Segment("demo",10,20)]; self.assertEqual(validate_show(ok),[])
  bad=[Segment("intro",0,10),Segment("demo",5,20)]; self.assertEqual(len(validate_show(bad)),1)
 def test_reminders(self):
  self.assertEqual(reminder_times([Segment("demo",10,20)]),[("demo",5)])
if __name__=="__main__": unittest.main()
