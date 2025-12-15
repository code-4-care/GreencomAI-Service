from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.models.Sector import Sector


@dataclass
class Company:
    id : int
    sector : Sector
    totalEmployees : int
    co2ReductionTarget : Decimal
    createdAt : datetime