[Reading 25 lines from start (total: 25 lines, 0 remaining)]

﻿import sys,unittest
from datetime import date
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from validate_payloads import validate_payload,make_summary
class Tests(unittest.TestCase):
 def setUp(self):
  self.valid={"name":"Test Customer","phone":"+2348012345678","service":"Home cleaning","preferred_date":"2027-01-15","guests":2,"notes":"Call before arrival"}
  self.today=date(2026,12,25)
 def test_valid(self): self.assertEqual(validate_payload(self.valid,self.today),[])
 def test_missing(self):
  d=dict(self.valid); del d["notes"]; self.assertIn("Missing required field: notes.",validate_payload(d,self.today))
 def test_wrong_type(self):
  d=dict(self.valid); d["guests"]="two"; self.assertIn("'guests' must be an integer.",validate_payload(d,self.today))
 def test_past_date(self):
  d=dict(self.valid); d["preferred_date"]="2026-12-24"; self.assertIn("'preferred_date' cannot be in the past.",validate_payload(d,self.today))
 def test_invalid_date(self):
  d=dict(self.valid); d["preferred_date"]="2027-02-30"; self.assertIn("'preferred_date' is not a valid calendar date.",validate_payload(d,self.today))
 def test_bool_not_int(self):
  d=dict(self.valid); d["guests"]=True; self.assertIn("'guests' must be an integer.",validate_payload(d,self.today))
 def test_non_object(self): self.assertEqual(validate_payload([],self.today),["Payload must be a JSON object."])
 def test_summary_review_flag(self):
  s=make_summary(self.valid,"booking_01.json"); self.assertTrue(s["human_review_required"])
  self.assertEqual(s["workflow_status"],"accepted_pending_human_review")
if __name__=="__main__": unittest.main(verbosity=2)

[executed on device: DESKTOP-BN2JH4R (45816f40-5dcd-472c-a8f3-1a0a843af30f)]