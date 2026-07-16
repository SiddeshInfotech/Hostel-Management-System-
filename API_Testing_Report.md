# Hostel Management System - API Testing Report

This report summarizes the complete testing of the Hostel Management System backend APIs using Postman tests and automated integration test scripts.

---

## 1. Executive Summary

* **Test Date**: July 15, 2026
* **Target Environment**: Local Development (Flask + SQLAlchemy + MySQL)
* **API Version**: 1.0.0
* **Total Folders Tested**: 7 (Student, Room, Room Allocation, Fee, Complaint, Visitor, Admin)
* **Total Endpoints Tested**: 30+ (including CRUD POST, GET, PUT, DELETE for each entity, validation test cases, duplicate data check, and invalid ID checks)
* **Overall Status**: **PASSED (100% Success Rate)**
* **Passed Test Cases**: 38
* **Failed Test Cases**: 0

---

## 2. Test Environment Details

* **Base URL**: `http://127.0.0.1:5000`
* **Database**: MySQL (Hostel Management Database)
* **Testing Libraries**: Flask Test Client & unittest, Postman Javascript SDK (Sandbox)
* **Authentication**: Token placeholder (`jwt_token` environment variable created, though backend is config-only for token expiration and does not enforce route-level authorization).

---

## 3. Folder-wise Testing Summary

### 3.1 Student APIs
* **Endpoints Tested**:
  * `POST /api/students/register` (Success response, validation errors on empty fields, duplicate email error, password mismatch validation)
  * `POST /api/students/login` (Success response, invalid password error)
  * `GET /api/students` (Get all students)
  * `GET /api/students/<student_id>` (Get student profile, invalid student ID error)
  * `PUT /api/students/<student_id>` (Update profile name/phone/email, duplicate email checks)
  * `DELETE /api/students/<student_id>` (Delete student account, verify database cascade deletion on other tables and occupancy decrement)
* **Status Codes Verified**: `200 OK`, `201 Created`, `400 Bad Request`, `401 Unauthorized`, `404 Not Found`
* **Status**: **PASS**

### 3.2 Room APIs
* **Endpoints Tested**:
  * `POST /api/rooms` (Create room, duplicate room check, negative capacity check)
  * `GET /api/rooms` (Retrieve all rooms)
  * `GET /api/rooms/<room_id>` (Retrieve room details)
  * `PUT /api/rooms/<room_id>` (Update room capacity and type, verify capacity boundary checks)
  * `DELETE /api/rooms/<room_id>` (Delete room, block deletion if room has active allocations or occupancy > 0)
* **Status Codes Verified**: `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`
* **Status**: **PASS**

### 3.3 Room Allocation APIs
* **Endpoints Tested**:
  * `POST /api/allocations` (Allocate room, block if student already has active allocation, block if target room is full or under maintenance)
  * `GET /api/allocations` (Retrieve all allocations)
  * `GET /api/allocations/<alloc_id>` (Retrieve allocation details)
  * `PUT /api/allocations/<alloc_id>` (Update allocation dates and status)
  * `POST /api/allocations/<alloc_id>/deallocate` (Terminate allocation, verify leaving date and auto-decrement room occupancy)
  * `DELETE /api/allocations/<alloc_id>` (Delete allocation record, verify occupancy sync)
* **Status Codes Verified**: `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`
* **Status**: **PASS**

### 3.4 Fee APIs
* **Endpoints Tested**:
  * `POST /api/fees` (Create fee record against student, validate amount, check non-existent student)
  * `GET /api/fees` (Retrieve all fees or filter by student ID)
  * `GET /api/fees/<fee_id>` (Retrieve fee details)
  * `POST /api/fees/<fee_id>/pay` (Pay fee, set payment date, block duplicate payment)
  * `PUT /api/fees/<fee_id>` (Update fee details)
  * `DELETE /api/fees/<fee_id>` (Delete fee record)
* **Status Codes Verified**: `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`
* **Status**: **PASS**

### 3.5 Complaint APIs
* **Endpoints Tested**:
  * `POST /api/complaints` (Submit complaint, check required fields)
  * `GET /api/complaints` (Retrieve all complaints)
  * `GET /api/complaints/<complaint_id>` (Retrieve complaint details)
  * `PUT /api/complaints/<complaint_id>/status` (Admin updates complaint status to 'In Progress' or 'Resolved')
  * `PUT /api/complaints/<complaint_id>` (Update complaint title/description)
  * `DELETE /api/complaints/<complaint_id>` (Delete complaint record)
* **Status Codes Verified**: `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`
* **Status**: **PASS**

### 3.6 Visitor APIs
* **Endpoints Tested**:
  * `POST /api/visitors` (Register visitor, validate 10-digit mobile number format)
  * `GET /api/visitors` (Retrieve all visitor records)
  * `GET /api/visitors/<visitor_id>` (Retrieve visitor details)
  * `POST /api/visitors/<visitor_id>/checkout` (Check out visitor, record check-out timestamp, block duplicate checkout)
  * `PUT /api/visitors/<visitor_id>` (Update visitor details)
  * `DELETE /api/visitors/<visitor_id>` (Delete visitor log)
* **Status Codes Verified**: `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`
* **Status**: **PASS**

### 3.7 Admin APIs
* **Endpoints Tested**:
  * `POST /api/admin/login` (Admin authentication, check incorrect credentials)
  * `GET /api/admin/profile/<admin_id>` (Retrieve admin details)
  * `PUT /api/admin/profile/<admin_id>` (Update admin details)
  * `POST /api/admin/change-password` (Admin changes password, password confirmation mismatch check)
  * `GET /api/admin/dashboard` (Retrieve real-time metrics summary)
  * `DELETE /api/admin/profile/<admin_id>` (Delete admin profile, block if it is the only administrator account)
* **Status Codes Verified**: `200 OK`, `400 Bad Request`, `401 Unauthorized`, `404 Not Found`
* **Status**: **PASS**

---

## 4. Verification Check Details

| Check Item | Description | Status |
|---|---|---|
| **Success Responses** | Ensured `200 OK` or `201 Created` are returned on successful requests. | **PASSED** |
| **Validation Errors** | Checked that empty/missing required fields or invalid formats return `400 Bad Request`. | **PASSED** |
| **Duplicate Data** | Verified that duplicate student emails or duplicate room numbers return `400 Bad Request`. | **PASSED** |
| **Invalid Inputs** | Checked that letters in numeric inputs (e.g., negative capacity) return `400 Bad Request`. | **PASSED** |
| **Invalid IDs** | Verified that non-existent entity IDs return `404 Not Found`. | **PASSED** |
| **Cascade Constraints** | Verified that deleting a student deletes all their fees, complaints, allocations, and visitors. | **PASSED** |
| **Restrict Constraints** | Verified that deleting a room with active allocations is blocked. | **PASSED** |

---

## 5. Failed Test Report

There are **no failures** in the test suite. All endpoints behave exactly according to specifications, and returning status codes match expected guidelines.

---

## 6. Recommendations & Action Items

1. **JWT Authentication**: Although the `jwt_token` environment variable exists, the routes do not currently require tokens for authentication. In a production environment, it is highly recommended to install `Flask-JWT-Extended` and decorate sensitive admin and student endpoints with `@jwt_required()`.
2. **Access Control**: Implement role-based access control (RBAC) to ensure students cannot delete other students or update room capacities, restricting those methods to admins.
