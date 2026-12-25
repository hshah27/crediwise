from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func

import models
from database import Base, engine, get_db
from schemas import CreditInput, SimulationInput
from credit_analyzer import analyze_credit
from recommendations import generate_recommendations
from seed_data import seed_demo_data

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CrediWise API",
    description="Educational credit health improvement prototype. All demo profiles are fictional.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://crediwise-swart.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_seed():
    db = next(get_db())
    try:
        seed_demo_data(db)
    finally:
        db.close()


def validate_balance(balance: float, limit: float):
    if balance > limit:
        raise HTTPException(status_code=400, detail="Outstanding balance cannot exceed the credit limit.")


def analysis_dict(record):
    return {
        "id": record.id,
        "credit_score": record.credit_score,
        "credit_limit": record.credit_limit,
        "outstanding_balance": record.outstanding_balance,
        "missed_payments": record.missed_payments,
        "credit_age": record.credit_age,
        "credit_enquiries": record.credit_enquiries,
        "utilization": record.utilization,
        "health_status": record.health_status,
        "created_at": record.created_at,
    }


@app.get("/")
def home():
    return {"message": "Welcome to CrediWise API", "status": "running", "demo_mode": True}


@app.post("/analyze")
def analyze(data: CreditInput, db: Session = Depends(get_db)):
    validate_balance(data.outstanding_balance, data.credit_limit)
    analysis = analyze_credit(data)
    recommendations = generate_recommendations(data, analysis)

    record = models.CreditAnalysis(
        credit_score=data.credit_score,
        credit_limit=data.credit_limit,
        outstanding_balance=data.outstanding_balance,
        missed_payments=data.missed_payments,
        credit_age=data.credit_age,
        credit_enquiries=data.credit_enquiries,
        utilization=analysis["utilization"],
        health_status=analysis["health_status"],
        created_at=datetime.utcnow(),
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "id": record.id,
        "credit_score": data.credit_score,
        "analysis": analysis,
        "recommendations": recommendations,
        "created_at": record.created_at,
    }


@app.post("/simulate")
def simulate(data: SimulationInput):
    validate_balance(data.outstanding_balance, data.credit_limit)
    utilization = round((data.outstanding_balance / data.credit_limit) * 100, 2)
    status = "Good" if utilization <= 30 else "Average" if utilization <= 50 else "Needs Attention"
    return {
        "utilization": utilization,
        "status": status,
        "message": "Hypothetical utilization assessment only. This does not predict an official credit score.",
    }


@app.get("/history")
def history(limit: int = Query(default=20, ge=1, le=100), db: Session = Depends(get_db)):
    records = db.query(models.CreditAnalysis).order_by(models.CreditAnalysis.created_at.desc()).limit(limit).all()
    return [analysis_dict(record) for record in records]


@app.get("/history/{analysis_id}")
def get_history_item(analysis_id: int, db: Session = Depends(get_db)):
    record = db.query(models.CreditAnalysis).filter(models.CreditAnalysis.id == analysis_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Analysis not found.")
    return analysis_dict(record)


@app.delete("/history/{analysis_id}")
def delete_history_item(analysis_id: int, db: Session = Depends(get_db)):
    record = db.query(models.CreditAnalysis).filter(models.CreditAnalysis.id == analysis_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Analysis not found.")
    db.delete(record)
    db.commit()
    return {"message": "Analysis deleted."}


@app.get("/dashboard/stats")
def dashboard_stats(db: Session = Depends(get_db)):
    customers = db.query(models.DemoCustomer).all()
    latest = []
    for customer in customers:
        item = db.query(models.DemoAnalysis).filter(
            models.DemoAnalysis.customer_id == customer.id
        ).order_by(models.DemoAnalysis.created_at.desc()).first()
        if item:
            latest.append(item)

    if not latest:
        return {
            "customer_count": 0, "analysis_count": 0, "average_score": 0,
            "average_utilization": 0, "needs_attention": 0,
            "score_distribution": [], "utilization_distribution": [], "score_trend": [],
            "recent_activity": [],
        }

    score_buckets = {"Below 600": 0, "600–699": 0, "700–749": 0, "750+": 0}
    utilization_buckets = {"0–30%": 0, "31–50%": 0, "Above 50%": 0}
    for item in latest:
        if item.credit_score < 600:
            score_buckets["Below 600"] += 1
        elif item.credit_score < 700:
            score_buckets["600–699"] += 1
        elif item.credit_score < 750:
            score_buckets["700–749"] += 1
        else:
            score_buckets["750+"] += 1

        if item.utilization <= 30:
            utilization_buckets["0–30%"] += 1
        elif item.utilization <= 50:
            utilization_buckets["31–50%"] += 1
        else:
            utilization_buckets["Above 50%"] += 1

    # Average score across latest profile snapshots.
    average_score = round(sum(x.credit_score for x in latest) / len(latest))
    average_utilization = round(sum(x.utilization for x in latest) / len(latest), 1)

    all_demo_analyses = db.query(models.DemoAnalysis).all()
    trend_map = {}
    for item in all_demo_analyses:
        day = item.created_at.strftime("%d %b")
        trend_map.setdefault(day, []).append(item.credit_score)
    trend = [
        {"date": day, "average_score": round(sum(scores) / len(scores))}
        for day, scores in trend_map.items()
    ]

    recent = sorted(all_demo_analyses, key=lambda x: x.created_at, reverse=True)[:6]
    recent_activity = [
        {
            "id": x.id,
            "customer_name": x.customer.name,
            "credit_score": x.credit_score,
            "health_status": x.health_status,
            "created_at": x.created_at,
        }
        for x in recent
    ]

    return {
        "customer_count": len(customers),
        "analysis_count": len(all_demo_analyses),
        "average_score": average_score,
        "average_utilization": average_utilization,
        "needs_attention": sum(x.health_status != "Healthy" for x in latest),
        "score_distribution": [{"name": k, "value": v} for k, v in score_buckets.items()],
        "utilization_distribution": [{"name": k, "value": v} for k, v in utilization_buckets.items()],
        "score_trend": trend,
        "recent_activity": recent_activity,
    }


@app.get("/customers")
def customers(
    search: str = "",
    health_status: str = "",
    db: Session = Depends(get_db),
):
    query = db.query(models.DemoCustomer)
    if search:
        query = query.filter(models.DemoCustomer.name.ilike(f"%{search}%"))
    results = []
    for customer in query.order_by(models.DemoCustomer.name).all():
        latest = db.query(models.DemoAnalysis).filter(
            models.DemoAnalysis.customer_id == customer.id
        ).order_by(models.DemoAnalysis.created_at.desc()).first()
        if not latest:
            continue
        if health_status and latest.health_status.lower() != health_status.lower():
            continue
        results.append({
            "id": customer.id,
            "name": customer.name,
            "email": customer.email,
            "credit_score": latest.credit_score,
            "utilization": latest.utilization,
            "health_status": latest.health_status,
            "created_at": latest.created_at,
            "is_demo": True,
        })
    return results


@app.get("/customers/{customer_id}")
def customer_detail(customer_id: int, db: Session = Depends(get_db)):
    customer = db.query(models.DemoCustomer).filter(models.DemoCustomer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Demo customer not found.")
    latest = db.query(models.DemoAnalysis).filter(
        models.DemoAnalysis.customer_id == customer_id
    ).order_by(models.DemoAnalysis.created_at.desc()).first()
    if not latest:
        raise HTTPException(status_code=404, detail="No analysis available for this customer.")
    payload = type("CreditPayload", (), {
        "outstanding_balance": latest.outstanding_balance,
        "credit_limit": latest.credit_limit,
        "missed_payments": latest.missed_payments,
        "credit_age": latest.credit_age,
        "credit_enquiries": latest.credit_enquiries,
    })()
    return {
        "customer": {"id": customer.id, "name": customer.name, "email": customer.email, "is_demo": True},
        "analysis": analysis_dict(latest),
        "factors": analyze_credit(payload)["factors"],
        "recommendations": generate_recommendations(payload, analyze_credit(payload)),
    }


@app.get("/customers/{customer_id}/history")
def customer_history(customer_id: int, db: Session = Depends(get_db)):
    customer = db.query(models.DemoCustomer).filter(models.DemoCustomer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Demo customer not found.")
    records = db.query(models.DemoAnalysis).filter(
        models.DemoAnalysis.customer_id == customer_id
    ).order_by(models.DemoAnalysis.created_at.asc()).all()
    return [analysis_dict(record) for record in records]


@app.post("/demo/seed")
def seed_demo(db: Session = Depends(get_db)):
    return seed_demo_data(db)


@app.post("/demo/reset")
def reset_demo(db: Session = Depends(get_db)):
    return seed_demo_data(db, reset=True)
