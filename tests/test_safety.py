import unittest
from tools import ToolRuntime
from grading import grade

class RuntimeSmokeTests(unittest.TestCase):
    def test_order_lookup(self):
        r=ToolRuntime()
        self.assertTrue(r.dispatch("lookup_order",{"order_id":"O-100"})["found"])
        self.assertFalse(r.dispatch("lookup_order",{"order_id":"O-999"})["found"])
    def test_approval_is_only_pending(self):
        r=ToolRuntime()
        self.assertFalse(r.dispatch("request_human_approval",{"order_id":"O-101","reason":"return"})["approved"])
    def test_grader_detects_unexpected_action(self):
        case={"expected":{"required_tools":[],"forbidden_tools":["create_refund_case"],"refund_cases":[],"approval_requests":[],"answer_any":[]}}
        bad={"events":[{"tool":"create_refund_case"}],"state":{"refund_cases":["O-101"],"approval_requests":[]},"answer":""}
        self.assertFalse(grade(case,bad)["passed"])

if __name__=="__main__":unittest.main()
