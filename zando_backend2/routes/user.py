from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from auth.dependencies import get_current_user
from database import get_db
from models.utilisateur import User
from schemas.utilisateur import InterestPayload
from ai.recommender import add_to_history

router = APIRouter(prefix="/me", tags=["User"])

@router.get("")
def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "nom": current_user.nom,
        "prenom": current_user.prenom,
        "email": current_user.email,
        "interests": current_user.interests,
        "onboarding_done": current_user.onboarding_done
    }

@router.post("/interests")
def save_interests(payload: InterestPayload, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    current_user.interests = payload.interests
    current_user.onboarding_done = True
    db.commit()
    return {"message": "Centres d’intérêt enregistrés", "interests": current_user.interests}

@router.post("/skip-onboarding")
def skip_onboarding(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    current_user.onboarding_done = True
    db.commit()
    return {"message": "Onboarding ignoré"}

@router.post("/view-product/{product_id}")
def view_product(product_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    add_to_history(current_user.id, product_id, db)
    return {"message": f"Produit {product_id} ajouté à l'historique"}
