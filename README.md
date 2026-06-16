## Project Reference

This project was completed as part of the Roadmap.sh Backend Developer roadmap.

Project URL:
https://roadmap.sh/projects/blogging-platform-api

# Personal Blog API

A RESTful Blog API built using **Python**, **Django**, and **Django REST Framework (DRF)**. This project allows users to perform complete CRUD (Create, Read, Update, Delete) operations on blog posts and search posts using query parameters.

## Overview

This API was developed as a backend learning project to understand:

* RESTful API design
* CRUD operations
* Django Models
* Django REST Framework Serializers
* APIView
* HTTP Methods
* HTTP Status Codes
* Query Parameters
* Search Functionality
* Database Operations
* API Testing with Postman

---

# Tech Stack

## Backend

* Python 3.x
* Django
* Django REST Framework (DRF)

## Database

* SQLite3

## Testing

* Postman

## Version Control

* Git
* GitHub

---

# Features

### Create Blog Post

Create a new blog post.

### Get All Blog Posts

Retrieve all available blog posts.

### Get Single Blog Post

Retrieve a specific blog post by ID.

### Update Blog Post

Update an existing blog post.

### Delete Blog Post

Delete an existing blog post.

### Search Blog Posts

Search blog posts using a query parameter.

Supported search fields:

* Title
* Content
* Category

Example:

```http
GET /posts/?term=django
```

---

# Project Structure

```text
blog_api/
│
├── blog/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── blog_api/
│   ├── settings.py
│   ├── urls.py
│
├── db.sqlite3
├── manage.py
└── requirements.txt
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/personal-blog-api.git
```

```bash
cd personal-blog-api
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Apply Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

## Run Development Server

```bash
python manage.py runserver
```

Server:

```text
http://127.0.0.1:8000/
```

---

# Database Schema

## Post Model

| Field     | Type                             |
| --------- | -------------------------------- |
| id        | AutoField (Primary Key)          |
| title     | CharField(max_length=100)        |
| content   | TextField                        |
| category  | CharField(max_length=50)         |
| tags      | JSONField(default=list)          |
| createdAt | DateTimeField(auto_now_add=True) |
| updatedAt | DateTimeField(auto_now=True)     |

---

# API Endpoints

Base URL

```text
http://127.0.0.1:8000/posts/
```

---

# Create Blog Post

### Endpoint

```http
POST /posts/
```

### Request Body

```json
{
    "title": "My First Blog Post",
    "content": "This is my first blog post.",
    "category": "Technology",
    "tags": ["Python", "Django", "DRF"]
}
```

### Success Response

```http
201 Created
```

### Response

```json
{
    "id": 1,
    "title": "My First Blog Post",
    "content": "This is my first blog post.",
    "category": "Technology",
    "tags": ["Python", "Django", "DRF"],
    "createdAt": "2026-06-16T10:00:00Z",
    "updatedAt": "2026-06-16T10:00:00Z"
}
```

---

# Get All Blog Posts

### Endpoint

```http
GET /posts/
```

### Success Response

```http
200 OK
```

### Response

```json
[
    {
        "id": 1,
        "title": "My First Blog Post",
        "content": "This is my first blog post.",
        "category": "Technology",
        "tags": ["Python", "Django"]
    }
]
```

---

# Get Single Blog Post

### Endpoint

```http
GET /posts/1/
```

### Success Response

```http
200 OK
```

### Error Response

```http
404 Not Found
```

```json
{
    "error": "Post not found"
}
```

---

# Update Blog Post

### Endpoint

```http
PUT /posts/1/
```

### Request Body

```json
{
    "title": "Updated Blog Post",
    "content": "Updated Content",
    "category": "Programming",
    "tags": ["Python", "REST API"]
}
```

### Success Response

```http
200 OK
```

### Response

```json
{
    "id": 1,
    "title": "Updated Blog Post",
    "content": "Updated Content",
    "category": "Programming",
    "tags": ["Python", "REST API"]
}
```

---

# Delete Blog Post

### Endpoint

```http
DELETE /posts/1/
```

### Success Response

```http
204 No Content
```

### Error Response

```http
404 Not Found
```

```json
{
    "error": "Post not found"
}
```

---

# Search Blog Posts

Search blog posts by title, content, or category.

### Endpoint

```http
GET /posts/?term=django
```

### Example

```http
GET /posts/?term=technology
```

### Success Response

```http
200 OK
```

### Response

```json
[
    {
        "id": 1,
        "title": "Learning Django",
        "content": "Django REST Framework Tutorial",
        "category": "Technology",
        "tags": ["Python", "Django"]
    }
]
```

---

# HTTP Status Codes

| Status Code | Meaning     |
| ----------- | ----------- |
| 200         | OK          |
| 201         | Created     |
| 204         | No Content  |
| 400         | Bad Request |
| 404         | Not Found   |

---

# Validation

The API validates incoming request data using Django REST Framework Serializers.

Validation includes:

* Required fields
* Data type validation
* Model field validation

Invalid requests return:

```http
400 Bad Request
```

Example:

```json
{
    "title": [
        "This field is required."
    ]
}
```

---

# Testing

All endpoints were tested using Postman.

Tested APIs:

```http
POST /posts/
GET /posts/
GET /posts/1/
PUT /posts/1/
DELETE /posts/1/
GET /posts/?term=django
```

---

# Future Improvements

* JWT Authentication
* User Registration
* User Login
* User-specific Blog Posts
* Pagination
* Filtering
* Ordering
* Permissions
* Swagger/OpenAPI Documentation
* PostgreSQL Database
* Docker Support
* Deployment on AWS/Render

---

# Learning Outcomes

This project demonstrates understanding of:

* Django Models
* Database Migrations
* Django REST Framework
* Serializers
* APIView
* CRUD Operations
* RESTful API Design
* Query Parameters
* Search Functionality
* HTTP Status Codes
* Exception Handling
* Postman Testing

---

# Author

Backend API developed using Django REST Framework as part of backend development practice and learning.
