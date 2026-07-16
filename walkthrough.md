# Hostel Management System - API Walkthrough & Documentation

This document describes the complete set of REST APIs implemented for the Hostel Management System using Flask, SQLAlchemy, and MySQL. It includes endpoint specifications, request/response examples, validation rules, and automated test execution logs.

---

## 1. Project Folder Structure

Below is the layout of the route configuration inside [app/routes/](file:///c:/Users/DELL/Hostel%20Management%20Backend/app/routes/):
```
Hostel Management Backend/
├── app/
│   ├── routes/
│   │   ├── __init__.py          # Exposes all Blueprints
│   │   ├── student_routes.py    # Student CRUD & Auth endpoints
│   │   ├── room_routes.py       # CRUD room endpoints
│   │   ├── allocation_routes.py # CRUD allocation & deallocation endpoints
│   │   ├── fee_routes.py        # CRUD fee record endpoints
│   │   ├── complaint_routes.py  # CRUD complaint endpoints
│   │   ├── visitor_routes.py    # CRUD visitor logs endpoints
│   │   └── admin_routes.py      # Admin CRUD, password management, & dashboard stats
│   ├── models/
│   ├── config.py
│   ├── extensions.py
│   └── __init__.py              # Registers all Blueprints
└── verify_api_endpoints.py      # Automated API integration verification script
```

---

## 2. API Endpoints Documentation

### 2.1 Student Registration, Profiles & Auth

#### **POST** `/api/students/register`
Registers a new student with validation and secure password hashing.
* **Request Body**:
  ```json
  {
      "name": "Jane Doe",
      "email": "jane@example.com",
      "phone": "9876543210",
      "password": "Password123",
      "confirm_password": "Password123"
  }
  ```
* **Success Response (`201 Created`)**:
  ```json
  {
      "status": "success",
      "message": "Student registered successfully!",
      "student": {
          "id": 1,
          "name": "Jane Doe",
          "email": "jane@example.com",
          "phone": "9876543210",
          "created_at": "2026-07-14T21:55:59",
          "updated_at": "2026-07-14T21:55:59"
      }
  }
  ```

#### **POST** `/api/students/login`
Authenticates student and returns their profile details (excluding password hash).
* **Request Body**:
  ```json
  {
      "email": "jane@example.com",
      "password": "Password123"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Login successful!",
      "student": {
          "id": 1,
          "name": "Jane Doe",
          "email": "jane@example.com",
          "phone": "9876543210",
          "created_at": "2026-07-14T21:55:59",
          "updated_at": "2026-07-14T21:55:59"
      }
  }
  ```

#### **GET** `/api/students`
Retrieves all students.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "students": [
          {
              "id": 1,
              "name": "Jane Doe",
              "email": "jane@example.com",
              "phone": "9876543210"
          }
      ]
  }
  ```

#### **GET** `/api/students/<id>`
Retrieves details of a single student.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "student": {
          "id": 1,
          "name": "Jane Doe",
          "email": "jane@example.com",
          "phone": "9876543210"
      }
  }
  ```

#### **PUT** `/api/students/<id>`
Updates student details.
* **Request Body**:
  ```json
  {
      "name": "Jane Doe Updated",
      "phone": "9999999999"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Student updated successfully!",
      "student": {
          "id": 1,
          "name": "Jane Doe Updated",
          "email": "jane@example.com",
          "phone": "9999999999"
      }
  }
  ```

#### **DELETE** `/api/students/<id>`
Deletes a student. Automatically triggers cascade deletes on fees, complaints, allocations, and visitors. Decrements room occupancy if student had an active allocation.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Student deleted successfully!"
  }
  ```

---

### 2.2 Room Management

#### **POST** `/api/rooms`
Creates a room. Room number must be unique.
* **Request Body**:
  ```json
  {
      "room_number": "101A",
      "room_type": "Double",
      "capacity": 2
  }
  ```
* **Success Response (`201 Created`)**:
  ```json
  {
      "status": "success",
      "message": "Room created successfully!",
      "room": {
          "id": 1,
          "room_number": "101A",
          "room_type": "Double",
          "capacity": 2,
          "occupancy": 0,
          "status": "Available"
      }
  }
  ```

#### **GET** `/api/rooms`
Retrieves all rooms.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "rooms": [
          {
              "id": 1,
              "room_number": "101A",
              "room_type": "Double",
              "capacity": 2,
              "occupancy": 0,
              "status": "Available"
          }
      ]
  }
  ```

#### **GET** `/api/rooms/<id>`
Retrieves details of a single room.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "room": {
          "id": 1,
          "room_number": "101A",
          "room_type": "Double",
          "capacity": 2,
          "occupancy": 0,
          "status": "Available"
      }
  }
  ```

#### **PUT** `/api/rooms/<id>`
Updates room properties. Capacity cannot be reduced below current occupancy.
* **Request Body**:
  ```json
  {
      "capacity": 3
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Room updated successfully!",
      "room": {
          "id": 1,
          "room_number": "101A",
          "room_type": "Double",
          "capacity": 3,
          "occupancy": 0,
          "status": "Available"
      }
  }
  ```

#### **DELETE** `/api/rooms/<id>`
Deletes a room. Fails if the room has active allocations or occupied beds.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Room deleted successfully!"
  }
  ```

---

### 2.3 Room Allocation

#### **POST** `/api/allocations`
Allocates a room to a student. Increases room occupancy automatically.
* **Request Body**:
  ```json
  {
      "student_id": 1,
      "room_id": 1,
      "allocation_date": "2026-07-14"
  }
  ```
* **Success Response (`201 Created`)**:
  ```json
  {
      "status": "success",
      "message": "Room allocated successfully!",
      "allocation": {
          "id": 1,
          "student_id": 1,
          "room_id": 1,
          "allocation_date": "2026-07-14",
          "leave_date": null,
          "status": "Active"
      }
  }
  ```

#### **GET** `/api/allocations`
Retrieves all room allocations.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "allocations": [
          {
              "id": 1,
              "student_id": 1,
              "room_id": 1,
              "allocation_date": "2026-07-14",
              "leave_date": null,
              "status": "Active"
          }
      ]
  }
  ```

#### **GET** `/api/allocations/<id>`
Retrieves a single allocation details.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "allocation": {
          "id": 1,
          "student_id": 1,
          "room_id": 1,
          "allocation_date": "2026-07-14",
          "leave_date": null,
          "status": "Active"
      }
  }
  ```

#### **PUT** `/api/allocations/<id>`
Updates allocation details.
* **Request Body**:
  ```json
  {
      "allocation_date": "2026-07-01"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Allocation updated successfully!",
      "allocation": {
          "id": 1,
          "allocation_date": "2026-07-01",
          "status": "Active"
      }
  }
  ```

#### **POST** `/api/allocations/<id>/deallocate`
Terminates an active room allocation. Sets leave date to today and decrements room occupancy.
* **Request Body**: `{}` (optional: can send `"leave_date": "YYYY-MM-DD"`)
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Room deallocated successfully!",
      "allocation": {
          "id": 1,
          "status": "Terminated",
          "leave_date": "2026-07-14"
      }
  }
  ```

#### **DELETE** `/api/allocations/<id>`
Deletes allocation record. Decrements room occupancy if allocation status was 'Active'.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Allocation deleted successfully!"
  }
  ```

---

### 2.4 Fee Management

#### **POST** `/api/fees`
Registers a fee against a student.
* **Request Body**:
  ```json
  {
      "student_id": 1,
      "amount": 5000.00,
      "due_date": "2026-08-15"
  }
  ```
* **Success Response (`201 Created`)**:
  ```json
  {
      "status": "success",
      "message": "Fee added successfully!",
      "fee": { "id": 1, "student_id": 1, "amount": 5000.00, "status": "Unpaid" }
  }
  ```

#### **GET** `/api/fees`
Retrieves all fees.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "fees": [
          { "id": 1, "student_id": 1, "amount": 5000.00, "status": "Unpaid" }
      ]
  }
  ```

#### **GET** `/api/fees/<id>`
Retrieves a single fee record.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "fee": { "id": 1, "student_id": 1, "amount": 5000.00, "status": "Unpaid" }
  }
  ```

#### **POST** `/api/fees/<id>/pay`
Marks the fee as paid and sets the payment date.
* **Request Body**: `{}`
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Fee marked as Paid successfully!",
      "fee": { "id": 1, "status": "Paid", "payment_date": "2026-07-14" }
  }
  ```

#### **PUT** `/api/fees/<id>`
Updates fee details.
* **Request Body**:
  ```json
  {
      "amount": 6000.00
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Fee record updated successfully!",
      "fee": { "id": 1, "amount": 6000.00 }
  }
  ```

#### **DELETE** `/api/fees/<id>`
Deletes a fee record.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Fee record deleted successfully!"
  }
  ```

---

### 2.5 Complaint Management

#### **POST** `/api/complaints`
Registers a student complaint.
* **Request Body**:
  ```json
  {
      "student_id": 1,
      "title": "Water Issue",
      "description": "No hot water in bathroom."
  }
  ```
* **Success Response (`201 Created`)**:
  ```json
  {
      "status": "success",
      "message": "Complaint submitted successfully!",
      "complaint": { "id": 1, "title": "Water Issue", "status": "Pending" }
  }
  ```

#### **GET** `/api/complaints`
Retrieves all complaints.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "complaints": [
          { "id": 1, "title": "Water Issue", "status": "Pending" }
      ]
  }
  ```

#### **GET** `/api/complaints/<id>`
Retrieves a single complaint.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "complaint": { "id": 1, "title": "Water Issue", "status": "Pending" }
  }
  ```

#### **PUT** `/api/complaints/<id>/status`
Admin updates the complaint resolution status.
* **Request Body**:
  ```json
  {
      "status": "In Progress"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Complaint status updated successfully!",
      "complaint": { "id": 1, "status": "In Progress" }
  }
  ```

#### **PUT** `/api/complaints/<id>`
Updates complaint details.
* **Request Body**:
  ```json
  {
      "title": "Water Issue Updated"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Complaint updated successfully!",
      "complaint": { "id": 1, "title": "Water Issue Updated" }
  }
  ```

#### **DELETE** `/api/complaints/<id>`
Deletes a complaint.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Complaint deleted successfully!"
  }
  ```

---

### 2.6 Visitor Management

#### **POST** `/api/visitors`
Registers a visitor. Validates 10-digit mobile numbers.
* **Request Body**:
  ```json
  {
      "student_id": 1,
      "name": "Alice Doe",
      "relationship": "Mother",
      "phone": "9876543210"
  }
  ```
* **Success Response (`201 Created`)**:
  ```json
  {
      "status": "success",
      "message": "Visitor registered successfully!",
      "visitor": { "id": 1, "name": "Alice Doe", "phone": "9876543210", "check_out_time": null }
  }
  ```

#### **GET** `/api/visitors`
Retrieves all visitor records.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "visitors": [
          { "id": 1, "name": "Alice Doe", "phone": "9876543210" }
      ]
  }
  ```

#### **GET** `/api/visitors/<id>`
Retrieves details of a single visitor.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "visitor": { "id": 1, "name": "Alice Doe", "phone": "9876543210" }
  }
  ```

#### **POST** `/api/visitors/<id>/checkout`
Checks out visitor.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Visitor checked out successfully!",
      "visitor": { "id": 1, "check_out_time": "21:56:00" }
  }
  ```

#### **PUT** `/api/visitors/<id>`
Updates visitor details.
* **Request Body**:
  ```json
  {
      "relationship": "Guardian"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Visitor record updated successfully!",
      "visitor": { "id": 1, "relationship": "Guardian" }
  }
  ```

#### **DELETE** `/api/visitors/<id>`
Deletes a visitor log.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Visitor record deleted successfully!"
  }
  ```

---

### 2.7 Admin Operations & Dashboard

#### **POST** `/api/admin/login`
Authenticates administrative logins.
* **Request Body**:
  ```json
  {
      "email": "admin@test.com",
      "password": "admin123"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Admin login successful!",
      "admin": { "id": 1, "name": "System Admin", "email": "admin@test.com" }
  }
  ```

#### **GET** `/api/admin/profile/<id>`
Retrieves admin details.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "admin": { "id": 1, "name": "System Admin", "email": "admin@test.com" }
  }
  ```

#### **PUT** `/api/admin/profile/<id>`
Updates admin profile details.
* **Request Body**:
  ```json
  {
      "name": "System Admin Updated"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Admin profile updated successfully!",
      "admin": { "id": 1, "name": "System Admin Updated", "email": "admin@test.com" }
  }
  ```

#### **POST** `/api/admin/change-password`
Changes admin password.
* **Request Body**:
  ```json
  {
      "admin_id": 1,
      "current_password": "admin123",
      "new_password": "newpassword123",
      "confirm_password": "newpassword123"
  }
  ```
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Password changed successfully!"
  }
  ```

#### **GET** `/api/admin/dashboard`
Returns total student metrics, room counts, pending complaints, pending unpaid fees, and visitor aggregates.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "dashboard": {
          "available_rooms": 2,
          "occupied_rooms": 0,
          "pending_complaints": 0,
          "pending_fees": 0,
          "todays_visitors": 1,
          "total_rooms": 2,
          "total_students": 2
      }
  }
  ```

#### **DELETE** `/api/admin/profile/<id>`
Deletes admin account. Blocked (returns `400 Bad Request`) if it's the only admin account.
* **Success Response (`200 OK`)**:
  ```json
  {
      "status": "success",
      "message": "Admin account deleted successfully!"
  }
  ```

---

## 3. Verification & Testing Results

I executed the complete, extended Flask API Integration Test Suite via the Flask Test Client:
`.\venv\Scripts\python test_extended.py`

### Test Output Log:
```
=========================================
      RUNNING FLASK API TEST SUITE
=========================================
test_admin_flow (__main__.ExtendedAPITestCase) ... ok
test_allocation_flow (__main__.ExtendedAPITestCase) ... ok
test_complaint_flow (__main__.ExtendedAPITestCase) ... ok
test_fee_flow (__main__.ExtendedAPITestCase) ... ok
test_room_flow (__main__.ExtendedAPITestCase) ... ok
test_student_flow (__main__.ExtendedAPITestCase) ... ok
test_visitor_flow (__main__.ExtendedAPITestCase) ... ok

----------------------------------------------------------------------
Ran 7 tests in 8.308s

OK
=========================================
     ALL EXTENDED APIS PASSED 100%!
=========================================
```
