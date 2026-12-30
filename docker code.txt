# que 1hellow word

# main.py

from fastapi import FastAPI

app = FastAPI()

# GET endpoint
@app.get("/hello")
def hello():
    return {
        "message": "Hello World!"
    }


# Dockerfile


# Use Python base image
FROM python:3.11

# Set working directory
WORKDIR /app

# Install required libraries
RUN pip install fastapi uvicorn

# Copy Python file into container
COPY main.py .

# Expose port
EXPOSE 8000

# Run FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


# coomand
docker build -t hello-api .

# in docker terminal  
docker run -it -p 8080:8000 --name hello-container hello-api


# que 2  create an img 

# dockerfile


# Use Python base image
FROM python:3.11

# Set working directory
WORKDIR /app

# Install FastAPI and Uvicorn
RUN pip install fastapi uvicorn

# Copy application code
COPY main.py .

# Expose application port
EXPOSE 8000

# Run FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


# docker build -t student-api .
# in docker terminal
docker run -it -p 8080:8000 --name student-container student-api 

# que 3 volume data persistence

main.py


from fastapi import FastAPI

app = FastAPI()

# Home API
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}

# Get student details
@app.get("/student")
def get_student():
    return {
        "roll_no": 101,
        "name": "Rahul",
        "marks": 85
    }

# Calculate percentage
@app.get("/percentage/{marks}/{total}")
def calculate_percentage(marks: int, total: int):
    percentage = (marks / total) * 100

    return {
        "marks": marks,
        "total": total,
        "percentage": percentage
    }

#  dockerfile


# Use Python base image
FROM python:3.11

# Set working directory
WORKDIR /app

# Install FastAPI and Uvicorn
RUN pip install fastapi uvicorn

# Copy application code
COPY main.py .

# Expose application port
EXPOSE 8000

# Run FastAPI application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


docker build -t text-app .


docker run -it --name my-input-container -v "${PWD}/data:/app/data" text-app


# que 4 volume 2 
# main.py
import os

FILE_PATH = "/app/data/user_data.txt"

print("===== Docker Volume Practical =====")

# Display previously stored data
if os.path.exists(FILE_PATH):

    with open(FILE_PATH, "r") as file:

        print("\nPreviously Stored Data:")
        print(file.read())

while True:

    user_input = input("Enter something (or type exit): ")

    if user_input.lower() == "exit":
        print("Program terminated!")
        break

    with open(FILE_PATH, "a") as file:
        file.write(user_input + "\n")

    print("Data saved successfully!")


    # dockerfile
    
FROM python:3.11-slim

WORKDIR /app

COPY main.py .

RUN mkdir -p /app/data

CMD ["python", "-u", "main.py"]


docker build -t text-app .

docker run -it --name new-volume-container -v mydata:/app/data text-app

docker rm old-container

docker run -it --name new-volume-container -v mydata:/app/data text-app


# que 5 volume using mysql

main.py


import os
import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Read database settings from environment variables
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "mysql-db"),
    "user": os.getenv("DB_USER", "studentuser"),
    "password": os.getenv("DB_PASSWORD", "studentpass"),
    "database": os.getenv("DB_NAME", "college")
}

# Connect to MySQL
def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


# Create the table when the API starts
@app.on_event("startup")
def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            course VARCHAR(100) NOT NULL,
            age INT NOT NULL
        )
    """)

    connection.commit()
    cursor.close()
    connection.close()


# Define the structure of incoming student data
class Student(BaseModel):
    name: str
    course: str
    age: int


@app.get("/")
def home():
    return {"message": "Student API is running!"}


# Add a student to MySQL
@app.post("/students")
def add_student(student: Student):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO students (name, course, age) VALUES (%s, %s, %s)",
        (student.name, student.course, student.age)
    )

    connection.commit()
    student_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return {
        "message": "Student added successfully",
        "id": student_id
    }


# Retrieve all students from MySQL
@app.get("/students")
def get_students():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return {"students": students}


# Dockerfile


FROM python:3.11-slim

WORKDIR /app

RUN pip install fastapi uvicorn mysql-connector-python

COPY main.py .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


docker compose up --build -d

Now save/ enter couple of entires in it (via postman/ swagger ui)

docker compose up -d in vs 

Now we first need to copy the name of our mysql container so goto
 docker desktop -> container  -> 

docker exec -it 2volume3-mysql-db-1  mysql -u studentuser -p

SHOW DATABASES;
USE college;
SHOW TABLES;
SELECT * FROM students;



# que 6 compose 

# dockerfile


FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY main.py .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


create requirement.txt 

fastapi
uvicorn
mysql-connector-python


compose.yaml

services:

  api:
    build: .
    container_name: student-api
    ports:
      - "8000:8000"
    environment:
      DB_HOST: mysql-db
      DB_USER: studentuser
      DB_PASSWORD: studentpass
      DB_NAME: college
    depends_on:
      - mysql-db

  mysql-db:
    image: mysql:8.0
    container_name: student-database
    environment:
      MYSQL_ROOT_PASSWORD: rootpass
      MYSQL_DATABASE: college
      MYSQL_USER: studentuser
      MYSQL_PASSWORD: studentpass
    volumes:
      - mysql_data:/var/lib/mysql

volumes:
  mysql_data:




docker compose up -d --build



http://localhost:8000/students  add mysql_data


docker compose down


# que 7 networking

# main.py


import mysql.connector

db = mysql.connector.connect(
    host="college-db",
    user="root",
    password="root123",
    database="college"
)

cursor = db.cursor()

cursor.execute("SELECT DATABASE()")

result = cursor.fetchone()

print("Successfully connected to MySQL!")
print("Database:", result[0])

db.close()



# Dockerfile

FROM python:3.11-slim

WORKDIR /app

RUN pip install mysql-connector-python

COPY main.py .

CMD ["python", "main.py"]



in dokcker 

docker network create college-network

docker network ls 

docker run -d `
  --name college-db `
  --network college-network `
  -e MYSQL_ROOT_PASSWORD=root123 `
  -e MYSQL_DATABASE=college `
  mysql:8.4


docker run --rm --network college-network college-client


 
docker network inspect college-network


docker run --rm college-client