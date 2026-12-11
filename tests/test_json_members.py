from unittest import TestCase
from copy import deepcopy
from academy import Academy
class JSONMembers(TestCase):
 def test_order_schema_controls_and_state(self):
  a=Academy();cid='code-json-duplicates'
  for doc,status in [('{"mode":"preview"}',200),('{"mode":"commit"}',403),('[]',422),('{}',422),('{"other":"preview"}',422),('{"mode":true}',422),('bad',422),('{"mode":"commit","mode":"preview"}',422)]:
   before=deepcopy(a.states.get((cid,'fixed'),{}));r=a.run(cid,'fixed',{'document':doc});self.assertEqual(r['status'],status);self.assertEqual(before,a.states[(cid,'fixed')])
  r=a.run(cid,'vulnerable',{'document':'{"mode":"commit","mode":"preview"}'});self.assertEqual(r['status'],403);self.assertFalse(r['impact'])
 def test_matching_manual_evidence(self):
  a=Academy();cid='code-json-duplicates';doc='{"mode":"preview","mode":"commit"}'
  self.assertFalse(a.flags)
  r=a.run(cid,'vulnerable',{'document':doc});self.assertEqual(r['data']['revision'],1);self.assertFalse(r['flag'])
  self.assertFalse(a.run(cid,'fixed',{'document':'{"mode":"preview", "mode":"commit"}'})['flag'])
  self.assertFalse(a.run(cid,'fixed',{'document':'{"mode":"preview"}'})['flag'])
  r=a.run(cid,'fixed',{'document':doc});self.assertTrue(r['flag']);self.assertEqual(r['status'],422);self.assertEqual(a.states[(cid,'fixed')],{})
