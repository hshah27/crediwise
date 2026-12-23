from pydantic import BaseModel, Field, ConfigDict


class CreditInput(BaseModel):
    credit_score: int = Field(ge=300, le=900)
    credit_limit: float = Field(gt=0)
    outstanding_balance: float = Field(ge=0)
    missed_payments: int = Field(ge=0)
    credit_age: float = Field(ge=0)
    credit_enquiries: int = Field(ge=0)


class SimulationInput(BaseModel):
    credit_limit: float = Field(gt=0)
    outstanding_balance: float = Field(ge=0)


class AnalysisResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    credit_score: int
    utilization: float
    health_status: str
