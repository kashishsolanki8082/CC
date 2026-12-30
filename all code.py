# Q1. Student Result Management API

import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "student_result.json"

class Student(BaseModel):
    id: int
    name: str
    marks: float = Field(ge=0)
    total_marks: float = Field(gt=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add student
@app.post("/students", status_code=201)
def add_student(student: Student):
    data = read_data()

    for s in data:
        if s["id"] == student.id:
            raise HTTPException(409, "Student ID already exists")

    if student.marks > student.total_marks:
        raise HTTPException(422, "Marks cannot exceed total marks")

    data.append(student.model_dump())
    save_data(data)

    return {"message": "Student added successfully"}


# GET - Students scoring more than 70%
@app.get("/students")
def get_students():
    data = read_data()

    result = [
        s for s in data
        if (s["marks"] / s["total_marks"]) * 100 > 70
    ]

    if not result:
        raise HTTPException(404, "No students found above 70%")

    return {
        "message": "Students fetched successfully",
        "data": result
    }


# PUT - Update complete student record
@app.put("/students/{id}")
def update_student(id: int, student: Student):
    data = read_data()

    for i, s in enumerate(data):
        if s["id"] == id:

            if student.marks > student.total_marks:
                raise HTTPException(422, "Marks cannot exceed total marks")

            updated = student.model_dump()
            updated["id"] = id
            data[i] = updated
            save_data(data)

            return {"message": "Student updated successfully", "data": updated}

    raise HTTPException(404, "Student not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload


# Q2. Employee Salary Management API



import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "employee_salary.json"

class Employee(BaseModel):
    id: int
    name: str
    department: str
    basic_salary: float = Field(gt=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add employee
@app.post("/employees", status_code=201)
def add_employee(employee: Employee):
    data = read_data()

    if not employee.department.strip():
        raise HTTPException(400, "Department cannot be empty")

    data.append(employee.model_dump())
    save_data(data)

    return {"message": "Employee added successfully"}


# GET - Calculate annual salary
@app.get("/employees")
def get_employees():
    data = read_data()

    result = []

    for e in data:
        result.append({
            "id": e["id"],
            "name": e["name"],
            "department": e["department"],
            "annual_salary": e["basic_salary"] * 12
        })

    return {"message": "Annual salary calculated successfully", "data": result}


# DELETE - Delete employee
@app.delete("/employees/{id}")
def delete_employee(id: int):
    data = read_data()

    for e in data:
        if e["id"] == id:
            data.remove(e)
            save_data(data)
            return {"message": "Employee deleted successfully"}

    raise HTTPException(404, "Employee not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload
 
# Q3. Product Discount Management API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "product_discount.json"

class Product(BaseModel):
    id: int
    product_name: str
    price: float = Field(ge=0)
    category: str

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add product
@app.post("/products", status_code=201)
def add_product(product: Product):
    data = read_data()

    if not product.product_name.strip():
        raise HTTPException(400, "Product name cannot be empty")

    data.append(product.model_dump())
    save_data(data)

    return {"message": "Product added successfully"}


# GET - Selling price after 10% discount
@app.get("/products/discount")
def get_discount():
    data = read_data()

    result = []

    for p in data:
        selling_price = p["price"] - (p["price"] * 10 / 100)

        result.append({
            "product_name": p["product_name"],
            "original_price": p["price"],
            "selling_price": selling_price
        })

    return {"message": "Discount calculated successfully", "data": result}


# GET - Products by category
@app.get("/products/category/{category}")
def get_category(category: str):
    data = read_data()

    if not category.strip():
        raise HTTPException(400, "Category cannot be empty")

    result = [
        p for p in data
        if p["category"].lower() == category.lower()
    ]

    if not result:
        raise HTTPException(404, "No products found in this category")

    return {"message": "Products fetched successfully", "data": result}


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# que 4 Q4. Library Book Management API

import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "library_books.json"

class Book(BaseModel):
    id: int
    title: str
    author: str
    available_copies: int = Field(ge=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add book
@app.post("/books", status_code=201)
def add_book(book: Book):
    data = read_data()

    if any(b["id"] == book.id for b in data):
        raise HTTPException(409, "Book ID already exists")

    data.append(book.model_dump())
    save_data(data)

    return {"message": "Book added successfully"}


# PATCH - Update available copies
@app.patch("/books/{id}")
def update_copies(id: int, copies: int = Query(ge=0)):
    data = read_data()

    for book in data:
        if book["id"] == id:

            if book["available_copies"] == 0:
                raise HTTPException(409, "Book is currently unavailable")

            book["available_copies"] = copies
            save_data(data)

            return {"message": "Book copies updated successfully", "data": book}

    raise HTTPException(404, "Book not found")


# GET - Books having available copies
@app.get("/books")
def get_books():
    data = read_data()

    result = [b for b in data if b["available_copies"] > 0]

    return {"message": "Available books fetched successfully", "data": result}


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload


# Q5. Movie Rating APi


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "movie_ratings.json"

class Movie(BaseModel):
    id: int
    movie_name: str
    genre: str
    rating: float = Field(ge=0, le=10)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add movie
@app.post("/movies", status_code=201)
def add_movie(movie: Movie):
    data = read_data()

    if not movie.genre.strip():
        raise HTTPException(400, "Genre cannot be empty")

    if any(m["id"] == movie.id for m in data):
        raise HTTPException(409, "Movie ID already exists")

    data.append(movie.model_dump())
    save_data(data)

    return {"message": "Movie added successfully"}


# GET - Movies having rating above 8
@app.get("/movies")
def get_movies():
    data = read_data()

    result = [m for m in data if m["rating"] > 8]

    if not result:
        raise HTTPException(404, "No movies found above rating 8")

    return {"message": "Movies fetched successfully", "data": result}


# GET - Movies sorted by rating descending
@app.get("/movies/sorted")
def get_sorted():
    data = read_data()

    result = sorted(data, key=lambda x: x["rating"], reverse=True)

    return {"message": "Movies sorted successfully", "data": result}


# GET - Movies by genre
# Added to check the question's invalid/empty genre condition
@app.get("/movies/genre/{genre}")
def get_genre(genre: str):
    data = read_data()

    if not genre.strip():
        raise HTTPException(400, "Genre cannot be empty")

    valid_genres = [m["genre"].lower() for m in data]

    if genre.lower() not in valid_genres:
        raise HTTPException(400, "Invalid genre")

    result = [m for m in data if m["genre"].lower() == genre.lower()]

    return {"message": "Movies fetched successfully", "data": result}


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# que 6 : customer purchase api
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "customer_purchases.json"

class Purchase(BaseModel):
    id: int
    customer_name: str
    product_name: str
    quantity: int = Field(gt=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add purchase
@app.post("/purchases", status_code=201)
def add_purchase(purchase: Purchase):
    data = read_data()

    name = purchase.customer_name.strip()

    if not name or name.isdigit():
        raise HTTPException(400, "Invalid customer name")

    if any(p["id"] == purchase.id for p in data):
        raise HTTPException(409, "Purchase ID already exists")

    data.append(purchase.model_dump())
    save_data(data)

    return {"message": "Purchase added successfully"}


# GET - Total quantity for each customer
@app.get("/purchases")
def get_total_quantity():
    data = read_data()

    result = {}

    for p in data:
        name = p["customer_name"]
        result[name] = result.get(name, 0) + p["quantity"]

    return {"message": "Total quantity calculated successfully", "data": result}


# GET - Purchases of a particular customer
@app.get("/purchases/customer/{name}")
def get_customer(name: str):
    data = read_data()

    result = [
        p for p in data
        if p["customer_name"].lower() == name.lower()
    ]

    if not result:
        raise HTTPException(404, "Customer has no purchase records")

    return {"message": "Customer purchases fetched successfully", "data": result}


# DELETE - Delete purchase
@app.delete("/purchases/{id}")
def delete_purchase(id: int):
    data = read_data()

    for p in data:
        if p["id"] == id:
            data.remove(p)
            save_data(data)
            return {"message": "Purchase deleted successfully"}

    raise HTTPException(404, "Purchase not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# Q7. Bank Account Management API


import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "bank_accounts.json"

class Account(BaseModel):
    account_id: int
    customer_name: str
    balance: float = Field(ge=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Create account
@app.post("/accounts", status_code=201)
def add_account(account: Account):
    data = read_data()

    for a in data:
        if a["account_id"] == account.account_id:
            raise HTTPException(409, "Account ID already exists")

    data.append(account.model_dump())
    save_data(data)

    return {"message": "Account created successfully"}


# PATCH - Deposit money
@app.patch("/accounts/{account_id}/deposit")
def deposit(account_id: int, amount: float = Query(gt=0)):
    data = read_data()

    for a in data:
        if a["account_id"] == account_id:

            a["balance"] += amount
            save_data(data)

            return {
                "message": "Amount deposited successfully",
                "updated_balance": a["balance"]
            }

    raise HTTPException(404, "Account not found")


# GET - Account details
@app.get("/accounts/{account_id}")
def get_account(account_id: int):
    data = read_data()

    for a in data:
        if a["account_id"] == account_id:
            return {
                "message": "Account details fetched successfully",
                "data": a
            }

    raise HTTPException(404, "Account not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload



# que 8 Attendence managementg FastAPI


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "student_attendance.json"

class Attendance(BaseModel):
    id: int
    student_name: str
    total_classes: int
    present_classes: int = Field(ge=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add attendance
@app.post("/attendance", status_code=201)
def add_attendance(attendance: Attendance):
    data = read_data()

    if attendance.total_classes == 0:
        raise HTTPException(400, "Total classes cannot be zero")

    if attendance.total_classes < 0:
        raise HTTPException(422, "Total classes cannot be negative")

    if attendance.present_classes > attendance.total_classes:
        raise HTTPException(422, "Present classes cannot exceed total classes")

    if any(a["id"] == attendance.id for a in data):
        raise HTTPException(409, "Student ID already exists")

    data.append(attendance.model_dump())
    save_data(data)

    return {"message": "Attendance added successfully"}


# GET - Attendance percentage of every student
@app.get("/attendance")
def get_percentage():
    data = read_data()

    result = []

    for a in data:
        if a["total_classes"] == 0:
            raise HTTPException(400, "Total classes cannot be zero")

        percentage = (a["present_classes"] / a["total_classes"]) * 100

        result.append({
            "student_name": a["student_name"],
            "attendance_percentage": round(percentage, 2)
        })

    return {"message": "Attendance calculated successfully", "data": result}


# GET - Students below 75%
@app.get("/attendance/below75")
def get_below_75():
    data = read_data()

    result = []

    for a in data:
        percentage = (a["present_classes"] / a["total_classes"]) * 100

        if percentage < 75:
            result.append({
                "student_name": a["student_name"],
                "attendance_percentage": round(percentage, 2)
            })

    if not result:
        raise HTTPException(404, "No students below 75% attendance")

    return {"message": "Students fetched successfully", "data": result}


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload


# Q9. Restaurant Order Management API


import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "restaurant_orders.json"

class Order(BaseModel):
    order_id: int
    customer_name: str
    food_item: str
    quantity: int = Field(gt=0, le=50)
    price_per_item: float

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Place order
@app.post("/orders", status_code=201)
def add_order(order: Order):
    data = read_data()

    if order.price_per_item <= 0:
        raise HTTPException(400, "Price must be greater than zero")

    if any(o["order_id"] == order.order_id for o in data):
        raise HTTPException(409, "Order ID already exists")

    data.append(order.model_dump())
    save_data(data)

    return {"message": "Order placed successfully"}


# GET - Calculate total bill
@app.get("/orders")
def get_bills():
    data = read_data()

    result = []

    for o in data:
        total = o["quantity"] * o["price_per_item"]

        result.append({
            "order_id": o["order_id"],
            "customer_name": o["customer_name"],
            "food_item": o["food_item"],
            "total_bill": total
        })

    return {"message": "Bills calculated successfully", "data": result}


# PATCH - Update order quantity
@app.patch("/orders/{order_id}")
def update_quantity(
    order_id: int,
    quantity: int = Query(gt=0, le=50)
):
    data = read_data()

    for o in data:
        if o["order_id"] == order_id:

            o["quantity"] = quantity
            save_data(data)

            return {"message": "Order quantity updated successfully", "data": o}

    raise HTTPException(404, "Order not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload


# Q10. Vehicle Management API


import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "vehicle_management.json"

class Vehicle(BaseModel):
    id: int
    vehicle_name: str
    vehicle_type: str
    price: float = Field(ge=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Register vehicle
@app.post("/vehicles", status_code=201)
def add_vehicle(vehicle: Vehicle):
    data = read_data()

    if any(v["id"] == vehicle.id for v in data):
        raise HTTPException(409, "Vehicle ID already exists")

    data.append(vehicle.model_dump())
    save_data(data)

    return {"message": "Vehicle registered successfully"}


# GET - Vehicles within price range
@app.get("/vehicles")
def get_vehicles(
    min_price: float = Query(ge=0),
    max_price: float = Query(ge=0)
):
    data = read_data()

    if min_price > max_price:
        raise HTTPException(400, "Minimum price cannot exceed maximum price")

    result = [
        v for v in data
        if min_price <= v["price"] <= max_price
    ]

    if not result:
        raise HTTPException(404, "No vehicles found in this price range")

    return {"message": "Vehicles fetched successfully", "data": result}


# PUT - Update complete vehicle
@app.put("/vehicles/{id}")
def update_vehicle(id: int, vehicle: Vehicle):
    data = read_data()

    for i, v in enumerate(data):
        if v["id"] == id:

            updated = vehicle.model_dump()
            updated["id"] = id
            data[i] = updated
            save_data(data)

            return {"message": "Vehicle updated successfully", "data": updated}

    raise HTTPException(404, "Vehicle not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# Q11. Inventory Stock Management API


import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "inventory_stock.json"

class Inventory(BaseModel):
    id: int
    item_name: str
    stock_quantity: int = Field(ge=0, le=10000)
    minimum_stock: int = Field(ge=0, le=10000)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add inventory item
@app.post("/inventory", status_code=201)
def add_item(item: Inventory):
    data = read_data()

    if item.minimum_stock > 10000:
        raise HTTPException(400, "Minimum stock cannot exceed 10000")

    if any(x["id"] == item.id for x in data):
        raise HTTPException(409, "Item ID already exists")

    data.append(item.model_dump())
    save_data(data)

    return {"message": "Inventory item added successfully"}


# GET - Items below minimum stock
@app.get("/inventory")
def get_low_stock():
    data = read_data()

    result = [
        x for x in data
        if x["stock_quantity"] < x["minimum_stock"]
    ]

    return {"message": "Low stock items fetched successfully", "data": result}


# PATCH - Update stock quantity
@app.patch("/inventory/{id}")
def update_stock(
    id: int,
    quantity: int = Query(ge=0, le=10000)
):
    data = read_data()

    for item in data:
        if item["id"] == id:

            item["stock_quantity"] = quantity
            save_data(data)

            return {"message": "Stock updated successfully", "data": item}

    raise HTTPException(404, "Inventory item not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# Q12. Course Registration API


import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "course_registrations.json"

class Registration(BaseModel):
    course_id: str
    course_name: str
    student_name: str
    credits: int = Field(ge=1, le=6)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Register student
@app.post("/registrations", status_code=201)
def add_registration(registration: Registration):
    data = read_data()

    for r in data:
        if (r["course_id"] == registration.course_id and
                r["student_name"].lower() == registration.student_name.lower()):
            raise HTTPException(409, "Student already registered for this course")

    data.append(registration.model_dump())
    save_data(data)

    return {"message": "Student registered successfully"}


# GET - Students registered for a course
@app.get("/registrations/{course_id}")
def get_registrations(course_id: str):
    data = read_data()

    result = [
        r for r in data
        if r["course_id"] == course_id
    ]

    if not result:
        raise HTTPException(404, "Course ID not found")

    return {"message": "Course registrations fetched successfully", "data": result}


# DELETE - Cancel registration
@app.delete("/registrations/{course_id}/{student_name}")
def delete_registration(course_id: str, student_name: str):
    data = read_data()

    for r in data:
        if (r["course_id"] == course_id and
                r["student_name"].lower() == student_name.lower()):

            data.remove(r)
            save_data(data)

            return {"message": "Registration cancelled successfully"}

    raise HTTPException(404, "Course registration not found")


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# Q13. Expense Tracker API


import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

FILE = "expense_tracker.json"

class Expense(BaseModel):
    id: int
    category: str
    description: str
    amount: float = Field(gt=0)

def read_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# POST - Add expense
@app.post("/expenses", status_code=201)
def add_expense(expense: Expense):
    data = read_data()

    if any(e["id"] == expense.id for e in data):
        raise HTTPException(409, "Expense ID already exists")

    data.append(expense.model_dump())
    save_data(data)

    return {"message": "Expense added successfully"}


# GET - Total expenses per category
@app.get("/expenses")
def get_category_total():
    data = read_data()

    result = {}

    for e in data:
        category = e["category"]
        result[category] = result.get(category, 0) + e["amount"]

    return {"message": "Category totals calculated successfully", "data": result}


# GET - Expenses above user-provided amount
@app.get("/expenses/filter")
def filter_expenses(amount: str):
    try:
        value = float(amount)
    except ValueError:
        raise HTTPException(400, "Amount must be numeric")

    data = read_data()

    result = [e for e in data if e["amount"] > value]

    return {"message": "Expenses filtered successfully", "data": result}


# GET - Expenses by category
@app.get("/expenses/category/{category}")
def get_category(category: str):
    data = read_data()

    result = [
        e for e in data
        if e["category"].lower() == category.lower()
    ]

    if not result:
        raise HTTPException(404, "Expense category not found")

    return {"message": "Category expenses fetched successfully", "data": result}


# RUN
# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

 # que 14 iris api


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pickle
import numpy as np

app = FastAPI(title="Iris Flower Prediction API")

# Load trained model
with open("iris_model.pkl", "rb") as file:
    model = pickle.load(file)


# Input data
class IrisData(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


# Home endpoint
@app.get("/")
def home():
    return {"message": "Iris Prediction API is running"}


# Prediction endpoint
@app.post("/predict")
def predict_iris(data: IrisData):

    try:
        # Prepare input
        input_data = np.array([[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]])

        # Predict flower class
        prediction = model.predict(input_data)

        # Convert class number to flower name
        flower_names = {
            0: "Setosa",
            1: "Versicolor",
            2: "Virginica"
        }

        result = flower_names.get(int(prediction[0]))

        if result is None:
            raise HTTPException(
                status_code=500,
                detail="Unknown flower prediction"
            )

        return {
            "prediction": result,
            "message": "Flower predicted successfully"
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error while predicting flower"
        )
# que 15 package api


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pickle
import numpy as np

app = FastAPI(title="Student Package Prediction API")

# Load trained model
with open("package_model.pkl", "rb") as file:
    model = pickle.load(file)


# Input data
class StudentData(BaseModel):
    cgpa: float = Field(ge=0, le=10)
    marks: float = Field(ge=0, le=100)


# Home endpoint
@app.get("/")
def home():
    return {"message": "Package Prediction API is running"}


# Prediction endpoint
@app.post("/predict")
def predict_package(data: StudentData):

    try:
        # Prepare input
        input_data = np.array([[
            data.cgpa,
            data.marks
        ]])

        # Predict package
        prediction = model.predict(input_data)

        package = float(prediction[0])

        if package < 0:
            raise HTTPException(
                status_code=500,
                detail="Invalid package prediction"
            )

        return {
            "cgpa": data.cgpa,
            "marks": data.marks,
            "predicted_package": round(package, 2),
            "unit": "LPA",
            "message": "Package predicted successfully"
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error while predicting package"
        )


