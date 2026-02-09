from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from auth.dependencies import get_current_user
from database import get_db
from ai.recommender import personalized_recommendation
from models.utilisateur import User
from models.product import Product

router = APIRouter(prefix="/recommendations", tags=["Recommendations"])

@router.get("/auto")
def get_auto_recommendations(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    recommandations = personalized_recommendation(user, db, top_k=5)
    rec_products = []
    for rec_name in recommandations:
        prod = db.query(Product).filter(Product.name == rec_name).first()
        if prod:
            rec_products.append({
                "id": prod.id,
                "name": prod.name,
                "category": prod.category,
                "price": prod.price,
                "stock": prod.stock
            })
    return {
        "user": {"id": user.id, "interests": user.interests},
        "recommendations": rec_products
    }
