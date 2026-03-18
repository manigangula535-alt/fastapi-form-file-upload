from fastapi import FastAPI, Form, Request, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import shutil, os

from passlib.context import CryptContext
from database import cursor, db

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Upload folder
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# 🔹 Home (Register Page)
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})


# 🔹 Register
@app.post("/register")
def register(username: str = Form(...), email: str = Form(...), password: str = Form(...)):
    try:
        hashed_password = pwd_context.hash(password)

        query = "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, hashed_password)

        cursor.execute(query, values)
        db.commit()

        return {"message": "User registered successfully ✅"}

    except Exception as e:
        print("❌ ERROR:", e)
        return {"error": str(e)}


# 🔹 Login Page
@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


# 🔹 Login
@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    try:
        query = "SELECT * FROM users WHERE username=%s"
        cursor.execute(query, (username,))
        user = cursor.fetchone()

        if user and pwd_context.verify(password, user[3]):
            return {"message": "Login successful ✅"}
        else:
            return {"error": "Invalid credentials ❌"}

    except Exception as e:
        print("❌ ERROR:", e)
        return {"error": str(e)}


# 🔹 Upload Page
@app.get("/upload", response_class=HTMLResponse)
def upload_page(request: Request):
    return templates.TemplateResponse("upload.html", {"request": request})


# 🔹 File Upload
@app.post("/upload")
async def upload_file(username: str = Form(...), file: UploadFile = File(...)):
    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return {"message": f"File uploaded by {username} ✅"}

    except Exception as e:
        print("❌ ERROR:", e)
        return {"error": str(e)}