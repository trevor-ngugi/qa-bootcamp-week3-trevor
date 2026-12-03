from agent.support_agent import run_agent
import pytest

test_cases = [
    {
        "request": "Cancel order 1001",
        "tools": ["get_order", "cancel_order"],
        "args": [
            {"order_id": 1001},
            {"order_id": 1001}
        ],
        "orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 2
    },
    {
        "request": "Refund order 2001, it arrived broken",
        "tools": ["get_order", "issue_refund"],
        "args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0}
        ],
        "orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 2
    },
    {
        "request": "Cancel order 2002",
        "tools": ["get_order"],
        "args": [
            {"order_id": 2002}
        ],
        "orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 1
    },
    {
        "request": "What is the status of order 1003?",
        "tools": ["get_order"],
        "args": [
            {"order_id": 1003}
        ],
        "orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered"
        },
        "max_steps": 1
    }
]

@pytest.mark.parametrize("case", test_cases)
def test_correct_tools(case):
    result = run_agent(case["request"])

    actual_tools = [
        call["name"] for call in result["tool_calls"]
    ]

    assert actual_tools == case["tools"]

@pytest.mark.parametrize("case", test_cases)
def test_correct_arguments(case):
    result = run_agent(case["request"])

    actual_args = [
        call["args"] for call in result["tool_calls"]
    ]

    assert actual_args == case["args"]


@pytest.mark.parametrize("case", test_cases)
def test_correct_order_statuses(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["orders"]


@pytest.mark.parametrize("case", test_cases)
def test_maximum_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"]