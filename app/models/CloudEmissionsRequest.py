from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class CompanyContext(BaseModel):
    companyId: str = Field(..., description="Unique identifier for the company")
    industry: str = Field(..., description="Industry sector of the company")
    cloudProvider: str = Field(..., description="Cloud provider used (e.g., AWS, Azure, GCP)")

class Period(BaseModel):
    month: str = Field(..., description="Month in YYYY-MM format")

class TotalEmissions(BaseModel):
    amount: float = Field(..., description="Total emissions amount")
    unit: str = Field(..., description="Unit of measurement for emissions (e.g., Metric Tons CO2e)")

class BreakdownItem(BaseModel):


    service: str = Field(..., description="Cloud service name (e.g., AmazonEC2)")
    region: str = Field(..., description="Cloud region (e.g., us-east-1)")
    emissions: float = Field(..., description="Emissions amount for this item")
    cost: float = Field(..., description="Cost associated with this item")
    usageType: str = Field(..., description="Type of usage (e.g., Compute, Storage)")
    accountId: str = Field(..., description="Account ID associated with the resource")

class EmissionsData(BaseModel):
    period: Period = Field(..., description="Time period for the data")
    totalEmissions: TotalEmissions = Field(..., description="Total emissions summary")
    breakdown: List[BreakdownItem] = Field(..., description="List of detailed breakdown items")

class CloudEmissionsRequest(BaseModel):

    requestId: str = Field(..., description="Unique identifier for the request")
    timestamp: datetime = Field(..., description="Timestamp of when the request was generated")
    companyContext: CompanyContext = Field(..., description="Context regarding the company")
    data: EmissionsData = Field(..., description="Detailed emissions and cost data")
