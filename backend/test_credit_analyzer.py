from types import SimpleNamespace
from credit_analyzer import analyze_credit


def test_credit_utilization_and_status():
    data = SimpleNamespace(
        outstanding_balance=45000,
        credit_limit=100000,
        missed_payments=2,
        credit_age=2,
        credit_enquiries=5,
    )
    result = analyze_credit(data)
    assert result["utilization"] == 45.0
    assert result["health_status"] == "Needs Attention"
