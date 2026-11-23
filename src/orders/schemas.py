from pydantic import BaseModel, Field
from decimal import Decimal
from typing import List, Optional

class CartItemRequest(BaseModel):
    variation_id: int
    quantity: int = Field(..., gt=0)

class CartSummary(BaseModel):
    total_items: int
    total_price: Decimal
    tax_amount: Decimal
    discount_amount: Decimal
    final_amount: Decimal
