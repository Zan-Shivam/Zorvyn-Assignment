# Zorvyn Finance Management API

A robust and secure Finance Management System built with **FastAPI**, featuring Role-Based Access Control (RBAC), data persistence with **SQLite**, and comprehensive financial analytics.

## 🚀 Features

- **User Management**: Create and manage users with specific roles.
- **Financial Record Tracking**: CRUD operations for income and expense transactions.
- **Role-Based Access Control (RBAC)**: Fine-grained permissions for Admin, Analyst, and Viewer roles.
- **Advanced Filtering**: Filter financial records by category, type (income/expense), and date ranges.
- **Financial Analytics**: 
    - Real-time balance calculation (Total Income - Total Expense).
    - Categorical spending analysis.
    - Monthly expense trends.
- **Automated Database Setup**: Automatic SQLite database initialization using SQLAlchemy.

## 🛠️ Tech Stack

- **Backend**: FastAPI
- **Database**: SQLite (SQLAlchemy ORM)
- **Validation**: Pydantic
- **Language**: Python 3.8+

## 📁 Project Structure

- `main.py`: Entry point of the application, containing all API route definitions.
- `models.py`: Database models for `User` and `Finance`.
- `schemas.py`: Pydantic models for data validation and API request/response serialization.
- `database.py`: Database connection settings and session management.
- `dependencies.py`: Security layer providing role verification and user authentication.
- `finance.db`: Local SQLite database file (created automatically on first run).

## ⚙️ Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd Zorvyn
    ```

2.  **Install dependencies**:
    ```bash
    pip install fastapi uvicorn sqlalchemy pydantic
    ```

### Running the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`. You can access the interactive Swagger documentation at `http://127.0.0.1:8000/docs`.

## 🔐 Role-Based Access Control (RBAC)

The system identifies users based on their `user_id` passed in the request header.

| Feature / Operation | Admin | Analyst | Viewer |
| :--- | :---: | :---: | :---: |
| Create User | ✅ | ✅ | ✅ |
| View All Financial Records | ✅ | ✅ | ✅ |
| Filtered View | ✅ | ✅ | ❌ |
| Create Financial Record | ✅ | ❌ | ❌ |
| Update Financial Record | ✅ | ❌ | ❌ |
| Delete Financial Record | ✅ | ❌ | ❌ |
| Get User Summary (Balance) | ✅ | ✅ | ✅ |
| Get Summary by Category | ✅ | ✅ | ❌ |
| Get Monthly Trends | ✅ | ✅ | ❌ |

## 📖 API Documentation (Highlights)

### User Endpoints

- **`POST /user`**: Create a new user (Role: Admin, Analyst, or Viewer).

### Finance Endpoints

- **`GET /finance/view`**: View all financial records. (Header: `user-id`)
- **`POST /finance/create_record`**: Create a new income/expense record. (**Admin only**)
- **`PUT /finance/record_update/{id}`**: Update an existing record. (**Admin only**)
- **`DELETE /finance/record_delete/{id}`**: Delete a record. (**Admin only**)
- **`GET /finance/summary/{id}`**: Get total income, expense, and net balance for a specific user.
- **`GET /finance/monthly_trend/{id}`**: Get a monthly breakdown of expenses. (**Admin/Analyst only**)

---

Developed for **Zorvyn** SDE Internship Assignment.
