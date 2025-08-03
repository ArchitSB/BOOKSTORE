# BookStore API

## Objective

This is a RESTful API for a bookstore management system built with FastAPI and SQLAlchemy. The API allows users to perform CRUD (Create, Read, Update, Delete) operations on books in a bookstore inventory. Each book has properties including title, author, price, and stock availability status.

## Technologies Used

- **FastAPI** - Modern, fast web framework for building APIs with Python
- **SQLAlchemy** - Python SQL toolkit and Object-Relational Mapping (ORM) library
- **Pydantic** - Data validation and settings management using Python type annotations
- **MySQL** - Relational database management system
- **PyMySQL** - Pure Python MySQL client library
- **Uvicorn** - Lightning-fast ASGI server implementation

## Project Structure

```
BookStore/
│
├── main.py           # FastAPI application and API endpoints
├── models.py         # SQLAlchemy database models
├── schemas.py        # Pydantic schemas for request/response validation
├── database.py       # Database connection and configuration
├── requirements.txt  # Project dependencies
└── README.md         # Project documentation
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- MySQL server installed and running
- pip package manager

### Database Setup

1. **Install MySQL** (if not already installed)
   ```bash
   # Ubuntu/Debian
   sudo apt update
   sudo apt install mysql-server
   
   # CentOS/RHEL
   sudo yum install mysql-server
   ```

2. **Start MySQL service**
   ```bash
   sudo systemctl start mysql
   sudo systemctl enable mysql
   ```

3. **Create database and user**
   ```sql
   mysql -u root -p
   
   CREATE DATABASE bookstore;
   CREATE USER 'bookuser'@'localhost' IDENTIFIED BY 'bookpass';
   GRANT ALL PRIVILEGES ON bookstore.* TO 'bookuser'@'localhost';
   FLUSH PRIVILEGES;
   EXIT;
   ```

### Application Setup

1. **Clone or download the project**
   ```bash
   cd /path/to/BookStore
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify database configuration**
   - Check `database.py` to ensure the DATABASE_URL matches your MySQL setup
   - Default: `mysql+pymysql://bookuser:bookpass@localhost/bookstore`

## How to Run

### Start the API Server

```bash
uvicorn main:app --reload
```

The API will be available at:
- **Base URL**: http://127.0.0.1:8000
- **Interactive API Documentation**: http://127.0.0.1:8000/docs
- **Alternative Documentation**: http://127.0.0.1:8000/redoc

### Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/books` | Get all books |
| GET | `/books/{book_id}` | Get a specific book by ID |
| POST | `/books` | Create a new book |
| PUT | `/books/{book_id}` | Update an existing book |
| DELETE | `/books/{book_id}` | Delete a book |

## API Testing

### Using FastAPI Interactive Documentation

1. Navigate to http://127.0.0.1:8000/docs
2. Use the interactive interface to test endpoints directly

### Using curl Commands

**Get all books:**
```bash
curl -X GET "http://127.0.0.1:8000/books"
```

**Get a specific book:**
```bash
curl -X GET "http://127.0.0.1:8000/books/1"
```

**Create a new book:**
```bash
curl -X POST "http://127.0.0.1:8000/books" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "The Great Gatsby",
       "author": "F. Scott Fitzgerald",
       "price": 12.99,
       "in_stock": true
     }'
```

**Update a book:**
```bash
curl -X PUT "http://127.0.0.1:8000/books/1" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "The Great Gatsby (Updated)",
       "author": "F. Scott Fitzgerald",
       "price": 15.99,
       "in_stock": true
     }'
```

**Delete a book:**
```bash
curl -X DELETE "http://127.0.0.1:8000/books/1"
```

### Using Python requests

```python
import requests

base_url = "http://127.0.0.1:8000"

# Get all books
response = requests.get(f"{base_url}/books")
print(response.json())

# Create a new book
new_book = {
    "title": "1984",
    "author": "George Orwell",
    "price": 13.99,
    "in_stock": True
}
response = requests.post(f"{base_url}/books", json=new_book)
print(response.json())
```

## Data Validation

The API includes robust data validation:

- **Title and Author**: Cannot be empty strings
- **Price**: Must be a positive number
- **In Stock**: Boolean value indicating availability

## Error Handling

The API returns appropriate HTTP status codes:

- `200` - Success
- `201` - Created
- `404` - Book not found
- `422` - Validation error
- `500` - Internal server error

## Development

### Running in Development Mode

```bash
uvicorn main:app --reload
```

### Database Schema

The application automatically creates the required database tables on startup using SQLAlchemy's `create_all()` method.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes as part of an internship assignment.
