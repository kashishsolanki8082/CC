
import json
from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field
from offline_setup import setup_offline_docs

app = FastAPI(docs_url=None, redoc_url=None)
setup_offline_docs(app)

# CHANGE 1: JSON filename according to question
FILE = "items.json"


# --------------------------------
# PYDANTIC MODEL
# CHANGE 2: Fields according to question
# --------------------------------
class Item(BaseModel):
    id: int
    name: str
    category: str
    price: float = Field(gt=0)


# --------------------------------
# READ JSON FILE
# --------------------------------
def read_data():
    with open(FILE, "r") as file:
        return json.load(file)


# --------------------------------
# SAVE JSON FILE
# --------------------------------
def save_data(data):
    with open(FILE, "w") as file:
        json.dump(data, file, indent=4)


# --------------------------------
# GET - ALL RECORDS
# Keep if question asks to display all
# --------------------------------
@app.get("/items")
def get_all():

    data = read_data()

    return {
        "message": "Data fetched successfully",
        "data": data
    }


# --------------------------------
# GET - RECORD BY ID
# Keep if question asks to search by ID
# CHANGE id field if needed
# --------------------------------
@app.get("/items/{id}")
def get_one(id: int = Path(description="ID of the item", example=1)):

    data = read_data()

    for item in data:
        if item["id"] == id:
            return {
                "message": "Record found successfully",
                "data": item
            }

    raise HTTPException(status_code=404, detail="Record not found")


# --------------------------------
# GET - SORTED RECORDS
# Keep if question asks for sorting
# CHANGE "price" to required field
# reverse=True = descending
# reverse=False = ascending
# --------------------------------
@app.get("/items/sorted")
def get_sorted():

    data = read_data()

    result = sorted(
        data,
        key=lambda x: x["price"],
        reverse=False
    )

    if not result:
        raise HTTPException(status_code=404, detail="No records found")

    return {
        "message": "Data sorted successfully",
        "data": result
    }


# --------------------------------
# POST - ADD NEW RECORD
# Keep if question asks to add/insert
# CHANGE duplicate condition if needed
# --------------------------------
@app.post("/items", status_code=201)
def add_item(item: Item):

    data = read_data()

    # Check duplicate ID
    for old_item in data:
        if old_item["id"] == item.id:
            raise HTTPException(
                status_code=409,
                detail="Record already exists"
            )

    # Add new record
    new_item = item.model_dump()
    data.append(new_item)

    save_data(data)

    return {
        "message": "Record added successfully",
        "data": new_item
    }


# --------------------------------
# PUT - UPDATE COMPLETE RECORD
# Keep if question asks to update all details
# CHANGE fields according to question
# --------------------------------
@app.put("/items/{id}")
def update_item(
    id: int,
    item: Item
):

    data = read_data()

    for i, old_item in enumerate(data):

        if old_item["id"] == id:

            # Update complete record
            data[i] = item.model_dump()

            save_data(data)

            return {
                "message": "Record updated successfully",
                "data": data[i]
            }

    raise HTTPException(
        status_code=404,
        detail="Record not found"
    )


# --------------------------------
# PATCH - UPDATE PARTICULAR FIELD
# Keep if question asks to update one field
# CHANGE "price" to required field
# Query is used for input validation
# --------------------------------
@app.patch("/items/{id}")
def update_part(
    id: int,
    price: float = Query(gt=0)
):

    data = read_data()

    for item in data:

        if item["id"] == id:

            # CHANGE field according to question
            item["price"] = price

            save_data(data)

            return {
                "message": "Record updated successfully",
                "data": item
            }

    raise HTTPException(
        status_code=404,
        detail="Record not found"
    )


# --------------------------------
# DELETE - DELETE BY ID
# Keep if question asks to delete
# CHANGE id field if needed
# --------------------------------
@app.delete("/items/{id}")
def delete_item(
    id: int = Path(description="ID of the item", example=1)
):

    data = read_data()

    for item in data:

        if item["id"] == id:

            data.remove(item)

            save_data(data)

            return {
                "message": "Record deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Record not found"
    )


# --------------------------------
# RUN API
# --------------------------------

# C:\ProgramData\Anaconda3\envs\four\python.exe -m uvicorn main:app --reload

# Swagger:
# http://127.0.0.1:8000/docs
