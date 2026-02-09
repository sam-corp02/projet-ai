from sqlalchemy.orm import Session
from models.product import Product
from models.user_history import UserHistory
from models.utilisateur import User
from ai.fallback import fallback_recommendation
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import List

def product_to_vector(product: Product, db: Session) -> np.ndarray:
    categories = [p.category for p in db.query(Product).all()]
    category_to_index = {cat: i for i, cat in enumerate(sorted(set(categories)))}
    
    vec = np.zeros(len(category_to_index))
    vec[category_to_index[product.category]] = 1
    return vec

def user_to_vector(user: User, db: Session) -> np.ndarray:
    categories = [p.category for p in db.query(Product).all()]
    category_to_index = {cat: i for i, cat in enumerate(sorted(set(categories)))}
    vec = np.zeros(len(category_to_index))

    if user.interests:
        for i in user.interests:
            if i in category_to_index:
                vec[category_to_index[i]] = 1

    history = db.query(UserHistory).filter(UserHistory.user_id == user.id).all()
    for h in history:
        prod = db.query(Product).filter(Product.id == h.product_id).first()
        if prod:
            vec[category_to_index[prod.category]] += 0.5
    return vec


def personalized_recommendation(user: User, db: Session, top_k: int = 5) -> List[str]:
    products = db.query(Product).all()
    if not products or (not user.interests and not db.query(UserHistory).filter(UserHistory.user_id == user.id).first()):
        return fallback_recommendation(db)

    product_vectors = np.array([product_to_vector(p, db) for p in products])
    user_vec = user_to_vector(user, db).reshape(1, -1)


    similarities = []
    for i, prod_vec in enumerate(product_vectors):
        sim = cosine_similarity(user_vec, prod_vec.reshape(1, -1))[0][0]
        similarities.append((products[i].name, sim))

    similarities.sort(key=lambda x: x[1], reverse=True)
    return [name for name, score in similarities[:top_k]]




def add_to_history(user_id: int, product_id: int, db: Session):
    entry = UserHistory(user_id=user_id, product_id=product_id)
    db.add(entry)
    db.commit()
