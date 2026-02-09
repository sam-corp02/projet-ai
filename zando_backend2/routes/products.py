from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.product import Product
from typing import List, Dict

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("", response_model=List[Dict])
def get_products(db: Session = Depends(get_db)):
    """
    Retourne tous les produits de la base de données
    """
    products = db.query(Product).all()
    return [
        {"id": p.id, "name": p.name, "category": p.category, "price": p.price, "stock": p.stock}
        for p in products
    ]
