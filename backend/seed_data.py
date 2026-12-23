from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import DemoCustomer, DemoAnalysis
from credit_analyzer import analyze_credit

PROFILES = [
    {"name": "Aarav Mehta", "email": "aarav.demo@crediwise.test", "score": 812, "limit": 180000, "balance": 27000, "missed": 0, "age": 7, "enquiries": 1},
    {"name": "Priya Sharma", "email": "priya.demo@crediwise.test", "score": 765, "limit": 120000, "balance": 30000, "missed": 0, "age": 5, "enquiries": 2},
    {"name": "Rohan Patel", "email": "rohan.demo@crediwise.test", "score": 698, "limit": 100000, "balance": 45000, "missed": 1, "age": 3, "enquiries": 3},
    {"name": "Ananya Desai", "email": "ananya.demo@crediwise.test", "score": 642, "limit": 90000, "balance": 58500, "missed": 2, "age": 2, "enquiries": 5},
    {"name": "Kabir Shah", "email": "kabir.demo@crediwise.test", "score": 590, "limit": 75000, "balance": 60000, "missed": 4, "age": 1, "enquiries": 6},
    {"name": "Neha Verma", "email": "neha.demo@crediwise.test", "score": 788, "limit": 150000, "balance": 22500, "missed": 0, "age": 6, "enquiries": 1},
    {"name": "Arjun Nair", "email": "arjun.demo@crediwise.test", "score": 720, "limit": 110000, "balance": 38500, "missed": 0, "age": 4, "enquiries": 4},
    {"name": "Isha Kapoor", "email": "isha.demo@crediwise.test", "score": 675, "limit": 80000, "balance": 36000, "missed": 1, "age": 1.5, "enquiries": 2},
]


def seed_demo_data(db: Session, reset: bool = False):
    existing = db.query(DemoCustomer).count()
    if existing and not reset:
        return {"seeded": False, "customers": existing, "message": "Demo data already exists."}

    if reset:
        db.query(DemoAnalysis).delete()
        db.query(DemoCustomer).delete()
        db.commit()

    now = datetime.utcnow()
    for profile in PROFILES:
        customer = DemoCustomer(
            name=profile["name"],
            email=profile["email"],
            is_demo=True,
        )
        db.add(customer)
        db.flush()

        # Four deterministic snapshots spanning roughly 90 days.
        for index, days_ago in enumerate([90, 60, 30, 0]):
            # Gentle, deterministic variation to make trend charts useful.
            balance = max(0, profile["balance"] + (3 - index) * profile["limit"] * 0.025)
            score = max(300, min(900, profile["score"] - (3 - index) * 4))
            payload = type("CreditPayload", (), {
                "outstanding_balance": balance,
                "credit_limit": profile["limit"],
                "missed_payments": profile["missed"],
                "credit_age": profile["age"],
                "credit_enquiries": profile["enquiries"],
            })()
            analysis = analyze_credit(payload)
            db.add(DemoAnalysis(
                customer_id=customer.id,
                credit_score=int(score),
                credit_limit=profile["limit"],
                outstanding_balance=round(balance, 2),
                missed_payments=profile["missed"],
                credit_age=profile["age"],
                credit_enquiries=profile["enquiries"],
                utilization=analysis["utilization"],
                health_status=analysis["health_status"],
                created_at=now - timedelta(days=days_ago),
            ))

    db.commit()
    return {"seeded": True, "customers": len(PROFILES), "message": "Demo data loaded."}
