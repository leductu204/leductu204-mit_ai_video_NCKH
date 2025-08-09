from fastapi import Request, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.controllers.v1.base import new_router
from app.models.credit_pricing import CreditPricing, get_db
from app.utils import utils
from pydantic import BaseModel

router = new_router()

class CreditPricingRequest(BaseModel):
    from_chars: int
    to_chars: int
    cost_credits: int

class CreditPricingResponse(BaseModel):
    id: int
    from_chars: int
    to_chars: int
    cost_credits: int

class CreditPricingListResponse(BaseModel):
    status: int = 200
    message: str = "success"
    data: List[CreditPricingResponse]

@router.get(
    "/credit-pricing",
    response_model=CreditPricingListResponse,
    summary="Get all credit pricing tiers"
)
def get_credit_pricing(request: Request, db: Session = Depends(get_db)):
    """Get all credit pricing tiers"""
    pricing_tiers = db.query(CreditPricing).order_by(CreditPricing.from_chars).all()
    
    data = [
        CreditPricingResponse(
            id=tier.id,
            from_chars=tier.from_chars,
            to_chars=tier.to_chars,
            cost_credits=tier.cost_credits
        )
        for tier in pricing_tiers
    ]
    
    return CreditPricingListResponse(data=data)

@router.post(
    "/credit-pricing",
    summary="Create a new credit pricing tier"
)
def create_credit_pricing(request: Request, body: CreditPricingRequest, db: Session = Depends(get_db)):
    """Create a new credit pricing tier"""
    
    # Check for overlapping ranges
    existing = db.query(CreditPricing).filter(
        ((CreditPricing.from_chars <= body.from_chars) & (CreditPricing.to_chars >= body.from_chars)) |
        ((CreditPricing.from_chars <= body.to_chars) & (CreditPricing.to_chars >= body.to_chars)) |
        ((CreditPricing.from_chars >= body.from_chars) & (CreditPricing.to_chars <= body.to_chars))
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Character range overlaps with existing pricing tier")
    
    if body.from_chars >= body.to_chars:
        raise HTTPException(status_code=400, detail="From characters must be less than to characters")
    
    new_pricing = CreditPricing(
        from_chars=body.from_chars,
        to_chars=body.to_chars,
        cost_credits=body.cost_credits
    )
    
    db.add(new_pricing)
    db.commit()
    db.refresh(new_pricing)
    
    response = {
        "id": new_pricing.id,
        "from_chars": new_pricing.from_chars,
        "to_chars": new_pricing.to_chars,
        "cost_credits": new_pricing.cost_credits
    }
    
    return utils.get_response(200, response)

@router.put(
    "/credit-pricing/{pricing_id}",
    summary="Update a credit pricing tier"
)
def update_credit_pricing(request: Request, pricing_id: int, body: CreditPricingRequest, db: Session = Depends(get_db)):
    """Update a credit pricing tier"""
    
    pricing = db.query(CreditPricing).filter(CreditPricing.id == pricing_id).first()
    if not pricing:
        raise HTTPException(status_code=404, detail="Credit pricing tier not found")
    
    # Check for overlapping ranges (excluding the current record)
    existing = db.query(CreditPricing).filter(
        CreditPricing.id != pricing_id,
        (
            ((CreditPricing.from_chars <= body.from_chars) & (CreditPricing.to_chars >= body.from_chars)) |
            ((CreditPricing.from_chars <= body.to_chars) & (CreditPricing.to_chars >= body.to_chars)) |
            ((CreditPricing.from_chars >= body.from_chars) & (CreditPricing.to_chars <= body.to_chars))
        )
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Character range overlaps with existing pricing tier")
    
    if body.from_chars >= body.to_chars:
        raise HTTPException(status_code=400, detail="From characters must be less than to characters")
    
    pricing.from_chars = body.from_chars
    pricing.to_chars = body.to_chars
    pricing.cost_credits = body.cost_credits
    
    db.commit()
    db.refresh(pricing)
    
    response = {
        "id": pricing.id,
        "from_chars": pricing.from_chars,
        "to_chars": pricing.to_chars,
        "cost_credits": pricing.cost_credits
    }
    
    return utils.get_response(200, response)

@router.delete(
    "/credit-pricing/{pricing_id}",
    summary="Delete a credit pricing tier"
)
def delete_credit_pricing(request: Request, pricing_id: int, db: Session = Depends(get_db)):
    """Delete a credit pricing tier"""
    
    pricing = db.query(CreditPricing).filter(CreditPricing.id == pricing_id).first()
    if not pricing:
        raise HTTPException(status_code=404, detail="Credit pricing tier not found")
    
    db.delete(pricing)
    db.commit()
    
    return utils.get_response(200, {"message": "Credit pricing tier deleted successfully"})

@router.get(
    "/credit-cost/{char_count}",
    summary="Get credit cost for specific character count"
)
def get_credit_cost(request: Request, char_count: int, db: Session = Depends(get_db)):
    """Get the credit cost for a specific character count"""
    
    pricing = db.query(CreditPricing).filter(
        CreditPricing.from_chars <= char_count,
        CreditPricing.to_chars >= char_count
    ).first()
    
    if pricing:
        cost = pricing.cost_credits
    else:
        cost = 100  # Default cost
    
    response = {
        "char_count": char_count,
        "cost_credits": cost
    }
    
    return utils.get_response(200, response)
