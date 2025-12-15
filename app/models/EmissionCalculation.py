from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.models.Company import Company


@dataclass
class EmissionCalculation:
    id : int
    company : Company
    periodMonth : datetime
    transportEmissions : Decimal
    itEquipmentEmissions : Decimal
    buildingEnergyEmissions : Decimal
    commutingEmissions : Decimal
    totalEmissions : Decimal
    emissionsPerEmployee : Decimal
    aiConfidence : Decimal
    calculatedAt : datetime