#TITLW: AI-Powered Edtech Learning 
#userid
#username
#password
#preferences
#placeholder
#url config
#api program
#ui(streamlit program)

#create a registration function
#create a ui and backend for that 
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient

app = FastAPI()

# CORS Middleware (optional, useful for Streamlit/frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB setup
client = MongoClient("mongodb://localhost:27017/")
db = client["USER"]
users_collection = db["users"]

# Request models
class RegisterModel(BaseModel):
    username: str
    password: str
    preferences: list[str] = []

class LoginModel(BaseModel):
    username: str
    password: str

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/Register")
def register(user: RegisterModel):
    if users_collection.find_one({"username": user.username}):
        raise HTTPException(status_code=400, detail="Username already exists")

    user_data = {
        "username": user.username,
        "password": user.password,
        "preferences": user.preferences
    }
    inserted = users_collection.insert_one(user_data)
    return {"message": "User registered successfully", "user_id": str(inserted.inserted_id)}

@app.post("/Login")
def login(user: LoginModel):
    found_user = users_collection.find_one({"username": user.username})
    if not found_user or found_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"message": "Login successful", "username": user.username}