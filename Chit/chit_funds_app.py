from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session
from datetime import datetime
import uvicorn

# Database Connection
# TODO: Replace with environment variables for production
# Example: DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://user:password@localhost/chitfunds")
DATABASE_URL = "mysql+pymysql://root:Kushal_2506@localhost/chitfunds"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# User Table (Admin, Agents, Members)
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False)  # Admin, Agent, Member
    created_at = Column(DateTime, default=datetime.utcnow)

# Chit Group Table
class ChitGroup(Base):
    __tablename__ = "chit_groups"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    total_amount = Column(Float, nullable=False)
    monthly_installment = Column(Float, nullable=False)
    duration_months = Column(Integer, nullable=False)
    auction_date = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)

# Chit Members (User enrollments)
class ChitMember(Base):
    __tablename__ = "chit_members"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    chit_id = Column(Integer, ForeignKey("chit_groups.id"), nullable=False)
    joined_at = Column(DateTime, default=datetime.utcnow)
    user = relationship("User")
    chit = relationship("ChitGroup")

# Payments Table
class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    chit_id = Column(Integer, ForeignKey("chit_groups.id"), nullable=False)
    amount_paid = Column(Float, nullable=False)
    payment_date = Column(DateTime, default=datetime.utcnow)
    user = relationship("User")
    chit = relationship("ChitGroup")

# Create tables
Base.metadata.create_all(bind=engine)

# FastAPI Application
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (you can restrict it later)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods
    allow_headers=["*"],  # Allows all headers
)


@app.get("/")
def home():
    return {"message": "Welcome to Chit Funds Management System"}

# API to create a new user
@app.post("/users/")
def create_user(name: str, email: str, password: str, role: str, db: Session = Depends(get_db)):
    new_user = User(name=name, email=email, password=password, role=role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# API to create a chit group
@app.post("/chits/")
def create_chit(name: str, total_amount: float, monthly_installment: float, duration_months: int, auction_date: datetime, db: Session = Depends(get_db)):
    new_chit = ChitGroup(name=name, total_amount=total_amount, monthly_installment=monthly_installment, duration_months=duration_months, auction_date=auction_date)
    db.add(new_chit)
    db.commit()
    db.refresh(new_chit)
    return new_chit

# Run server
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
