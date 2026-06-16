from unittest import result

from fastapi import FastAPI
from psutil import users
from auth import create_token, get_current_user, hash_password, verify_password
from models import LoginUser, RegisterUser, Category, TaskCreate, TaskUpdate
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.exceptions import HTTPException
from fastapi import Depends
from database import supabase

app  = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to JWT Project"}
    

@app.post("/register")
def register(user: RegisterUser):
    existing_user = supabase.table("users").select("*").eq("email", user.email).execute()
    if existing_user.data:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    hashed = hash_password(user.password)
    new_user = supabase.table("users").insert({"email": user.email, "password": hashed, "name": user.name}).execute()
    return {"message": "User registered successfully", "user_id": new_user.data[0]}


@app.post("/login")
def login(user: LoginUser):
    result = supabase.table("users").select("*").eq("email", user.email).execute()

    if not result.data:
        raise HTTPException(
            status_code=400,
            detail="Invalid Username or Password"
        )

    db_user = result.data[0]

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(
            status_code=400,
            detail="Invalid Username or Password"
        )

    token = create_token({"user_id": db_user["id"]})

    return {
        "message": "Login successful",
        "token": token
    }

@app.post("/categories")
def create_category(category: Category,
                    user_id: str = Depends(get_current_user)):

    print("CATEGORY:", category.name)
    print("USER ID:", user_id)

    result = supabase.table("categories").insert({
        "name": category.name,
        "user_id": user_id
    }).execute()

    return {
        "message": "Category created successfully",
        "category_id": result.data[0]
    }

@app.get("/get_categories")
def get_categories(user_id: str = Depends(get_current_user)):
    result = supabase.table("categories").select("*").eq("user_id", user_id).execute()
    return result.data

@app.post("/task")
def create_task(task: TaskCreate, user_id: str = Depends(get_current_user)):
    result = supabase.table("tasks").insert({
        "title": task.title,
        "description": task.description,
        "category_id": task.category_id,
        "user_id": user_id
    }).execute()

    return {
        "message": "Task created successfully",
        "task_id": result.data[0]
    }

@app.get("/get_task")
def get_task(user_id: str = Depends(get_current_user)):
    result = supabase.table("tasks").select("*").eq("user_id", user_id).execute()
    return result.data

@app.get("/get_task/{task_id}")
def get_task(task_id: str, user_id: str = Depends(get_current_user)):
    result = supabase.table("tasks").select("*").eq("id", task_id).eq("user_id", user_id).execute()
    return result.data[0]

@app.get("delete_task/{task_id}")
def delete_task(task_id: str, user_id: str = Depends(get_current_user)):
    supabase.table("tasks").delete().eq("id", task_id).eq("user_id", user_id).execute()
    return {"message": "Task deleted successfully"}

