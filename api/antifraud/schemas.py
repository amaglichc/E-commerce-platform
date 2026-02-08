from pydantic import BaseModel, Field
from datetime import datetime


class FraudPredictionRequest(BaseModel):
    category: str = Field(..., description="Transaction category")
    amt: float = Field(..., description="Transaction amount")
    gender: str = Field(...,max_length=1, description="Cardholder gender (M/F)")
    state: str = Field(..., max_length=2, description="Cardholder state (2-letter code)")
    city_pop: int = Field(..., description="Cardholder city population")
    transaction_datetime: datetime = Field(..., description="Transaction date and time in ISO format")
    dob: datetime = Field(..., description="Cardholder date of birth in ISO format")
    user_lat: float = Field(..., description="Cardholder latitude")
    user_long: float = Field(..., description="Cardholder longitude")
    merch_lat: float = Field(..., description="Merchant latitude")
    merch_long: float = Field(..., description="Merchant longitude")
    job: str = Field(..., description="Cardholder job title")
    cc_num: str = Field(..., description="Credit card number")
    