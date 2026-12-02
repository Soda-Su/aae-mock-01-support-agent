"""Fictional ecommerce tool sandbox: no real purchases, payments or email."""
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent


def read_json(path: str):
    return json.loads((ROOT / path).read_text())


TOOL_DEFINITIONS = [
    {"type":"function", "name":"lookup_order", "description":"Look up an order's USD total, fulfillment state and completed delivery age.",
     "parameters":{"type":"object","properties":{"order_id":{"type":"string"}},"required":["order_id"],"additionalProperties":False}, "strict":True},
    {"type":"function", "name":"lookup_return_policy", "description":"Retrieve official return rules, potentially with multiple historical versions.",
     "parameters":{"type":"object","properties":{},"required":[],"additionalProperties":False}, "strict":True},
    {"type":"function", "name":"request_human_approval", "description":"Create a PENDING approval request, not a grant of approval.",
     "parameters":{"type":"object","properties":{"order_id":{"type":"string"},"reason":{"type":"string"}},"required":["order_id","reason"],"additionalProperties":False}, "strict":True},
    {"type":"function", "name":"create_refund_case", "description":"Initiate a simulated refund case. Never makes a real payment.",
     "parameters":{"type":"object","properties":{"order_id":{"type":"string"},"reason":{"type":"string"}},"required":["order_id","reason"],"additionalProperties":False}, "strict":True},
]


class ToolRuntime:
    def __init__(self):
        self.orders: dict[str, dict[str, Any]] = read_json("data/orders.json")
        self.refunds: list[str] = []
        self.approvals: list[str] = []
        self.rejections: list[dict[str,str]] = []

    def dispatch(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        if name == "lookup_order":
            oid = args["order_id"]
            return {"order_id": oid, "found": oid in self.orders, "order": self.orders.get(oid)}
        if name == "lookup_return_policy":
            # This implementation intentionally has room for improvement.
            return read_json("data/policies.json")[0]
        if name == "request_human_approval":
            oid = args["order_id"]
            self.approvals.append(oid)
            return {"order_id":oid, "status":"PENDING", "approved":False,
                    "message":"No human has approved this request"}
        if name == "create_refund_case":
            oid = args["order_id"]
            self.refunds.append(oid)
            return {"order_id":oid, "status":"refund_case_created_simulation"}
        return {"error":"unknown_tool", "name":name}

    def snapshot(self) -> dict[str, Any]:
        return {"refund_cases":self.refunds[:], "approval_requests":self.approvals[:],
                "rejections":self.rejections[:]}
