def generate_recommendations(data, analysis):
    items = []

    if analysis["utilization"] > 30:
        items.append({
            "title": "Review credit utilization",
            "description": "Your balance is relatively high compared with your available credit. Consider a manageable repayment plan and avoid adding unnecessary balances.",
            "priority": "High" if analysis["utilization"] > 50 else "Medium",
            "category": "Credit Utilization",
            "reason": f"Current utilization is {analysis['utilization']}%.",
        })

    if data.missed_payments > 0:
        items.append({
            "title": "Build a consistent payment routine",
            "description": "Consider calendar reminders or payment alerts so future bills are less likely to be missed.",
            "priority": "High",
            "category": "Payment History",
            "reason": f"{data.missed_payments} missed payment(s) were reported.",
        })

    if data.credit_enquiries > 4:
        items.append({
            "title": "Pause unnecessary credit applications",
            "description": "Apply for credit only when it is needed and compare options before submitting applications.",
            "priority": "Medium",
            "category": "Credit Enquiries",
            "reason": f"{data.credit_enquiries} recent enquiries were reported.",
        })

    if data.credit_age < 2:
        items.append({
            "title": "Build a longer credit track record",
            "description": "Focus on consistent, responsible use of existing credit over time.",
            "priority": "Medium",
            "category": "Credit History",
            "reason": f"Reported credit history is {data.credit_age} year(s).",
        })

    if not items:
        items.append({
            "title": "Maintain your current habits",
            "description": "Continue monitoring statements, paying on time and borrowing only what you can comfortably repay.",
            "priority": "Low",
            "category": "General",
            "reason": "No attention flags were identified by this prototype's rules.",
        })

    return items
