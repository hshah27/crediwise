def analyze_credit(data):
    utilization = (data.outstanding_balance / data.credit_limit) * 100

    if utilization <= 30:
        utilization_status = "Good"
    elif utilization <= 50:
        utilization_status = "Average"
    else:
        utilization_status = "Needs Attention"

    if data.missed_payments == 0:
        payment_status = "Good"
    elif data.missed_payments <= 2:
        payment_status = "Average"
    else:
        payment_status = "Needs Attention"

    if data.credit_age >= 5:
        age_status = "Good"
    elif data.credit_age >= 2:
        age_status = "Average"
    else:
        age_status = "Needs Attention"

    if data.credit_enquiries <= 2:
        enquiry_status = "Good"
    elif data.credit_enquiries <= 4:
        enquiry_status = "Average"
    else:
        enquiry_status = "Needs Attention"

    factors = [
        {"factor": "Credit Utilization", "status": utilization_status, "value": round(utilization, 2)},
        {"factor": "Payment History", "status": payment_status, "value": data.missed_payments},
        {"factor": "Credit History Age", "status": age_status, "value": data.credit_age},
        {"factor": "Credit Enquiries", "status": enquiry_status, "value": data.credit_enquiries},
    ]

    attention_count = sum(f["status"] == "Needs Attention" for f in factors)
    if attention_count == 0:
        health_status = "Healthy"
    elif attention_count <= 2:
        health_status = "Needs Attention"
    else:
        health_status = "High Risk"

    return {
        "utilization": round(utilization, 2),
        "health_status": health_status,
        "factors": factors,
    }
