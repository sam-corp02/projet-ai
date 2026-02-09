from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routes import auth, user, products, recommendations

Base.metadata.create_all(bind=engine)

app = FastAPI(title="notre projet marketplace ia ")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)




app.include_router(auth.router)
app.include_router(user.router)
app.include_router(products.router)
app.include_router(recommendations.router)
