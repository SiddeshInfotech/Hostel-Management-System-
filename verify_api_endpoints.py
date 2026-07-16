import urllib.request
import json
import datetime
from werkzeug.security import generate_password_hash
from app import create_app, db
from app.models.admin import Admin
from app.models.student import Student
from app.models.room import Room

BASE_URL = "http://127.0.0.1:5000"

def send_request(method, endpoint, payload=None):
    url = f"{BASE_URL}{endpoint}"
    data = json.dumps(payload).encode('utf-8') if payload else None
    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as response:
            return response.status, json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8')
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, {"message": body}
    except Exception as e:
        return 500, {"message": str(e)}

def seed_database():
    print("-> Seeding Database for API testing...")
    app = create_app('development')
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Seed Admin
        admin = Admin(
            name="System Admin",
            email="admin@test.com",
            password_hash=generate_password_hash("admin123")
        )
        db.session.add(admin)

        # Seed Student
        student = Student(
            name="John Doe",
            email="john@test.com",
            phone="9988776655",
            password_hash=generate_password_hash("password123")
        )
        db.session.add(student)

        # Seed another Student (Alice)
        student2 = Student(
            name="Alice Smith",
            email="alice@test.com",
            phone="1122334455",
            password_hash=generate_password_hash("password123")
        )
        db.session.add(student2)

        # Seed Room
        room = Room(
            room_number="101B",
            room_type="Single",
            capacity=1,
            occupancy=0,
            status="Available"
        )
        db.session.add(room)

        db.session.commit()
        print("-> Database Seeded successfully.\n")

def run_tests():
    print("=========================================")
    print("       TESTING SYSTEM BACKEND APIS       ")
    print("=========================================\n")

    # 1. Test Student Login API
    print("1. Testing Student Login API:")
    status, res = send_request("POST", "/api/students/login", {"email": "john@test.com", "password": "password123"})
    print(f"   Correct Login -> Status: {status} | Res: {res}")
    assert status == 200, "Student Login failed"
    status, res = send_request("POST", "/api/students/login", {"email": "john@test.com", "password": "wrong_password"})
    print(f"   Incorrect Login -> Status: {status} | Res: {res}")
    assert status == 401, "Mismatched login validation failed"

    # 2. Test Room CRUD API
    print("\n2. Testing Room Management CRUD:")
    status, res = send_request("POST", "/api/rooms", {"room_number": "102B", "room_type": "Double", "capacity": 2})
    print(f"   Create Room -> Status: {status} | Res: {res}")
    assert status == 201, "Room creation failed"
    status, res = send_request("POST", "/api/rooms", {"room_number": "102B", "room_type": "Double", "capacity": 2})
    print(f"   Create Duplicate Room -> Status: {status} | Res: {res}")
    assert status == 400, "Duplicate room number check failed"
    status, res = send_request("GET", "/api/rooms")
    print(f"   Get All Rooms -> Status: {status} | Total Rooms: {len(res.get('rooms', []))}")
    assert status == 200 and len(res.get('rooms', [])) == 2, "Get all rooms failed"
    status, res = send_request("PUT", "/api/rooms/2", {"capacity": 3})
    print(f"   Update Room Capacity -> Status: {status} | Res: {res}")
    assert status == 200 and res['room']['capacity'] == 3, "Update room failed"

    # 3. Test Room Allocation API
    print("\n3. Testing Room Allocation API:")
    status, res = send_request("POST", "/api/allocations", {"student_id": 1, "room_id": 1})
    print(f"   Allocate Student 1 to Single Room 101B -> Status: {status} | Res: {res}")
    assert status == 201, "Room allocation failed"
    
    # Test allocation increments room occupancy
    status, res = send_request("GET", "/api/rooms/1")
    print(f"   Verify Room 1 Occupancy -> Occupancy: {res['room']['occupancy']} | Status: {res['room']['status']}")
    assert res['room']['occupancy'] == 1 and res['room']['status'] == 'Full', "Room occupancy/status update failed"

    # Test prevent allocation to full room
    status, res = send_request("POST", "/api/allocations", {"student_id": 2, "room_id": 1})
    print(f"   Allocate Student 2 to Full Room 1 -> Status: {status} | Res: {res}")
    assert status == 400, "Allocation to full room restriction failed"

    # Test prevent duplicate active allocation
    status, res = send_request("POST", "/api/allocations", {"student_id": 1, "room_id": 2})
    print(f"   Duplicate Allocation for Student 1 -> Status: {status} | Res: {res}")
    assert status == 400, "Duplicate active allocation restriction failed"

    # Test deallocation
    status, res = send_request("POST", "/api/allocations/1/deallocate", {})
    print(f"   Deallocate Room -> Status: {status} | Res: {res}")
    assert status == 200, "Deallocation failed"
    status, res = send_request("GET", "/api/rooms/1")
    print(f"   Verify Room 1 Occupancy after deallocation -> Occupancy: {res['room']['occupancy']} | Status: {res['room']['status']}")
    assert res['room']['occupancy'] == 0 and res['room']['status'] == 'Available', "Room deallocation update failed"

    # 4. Test Fee Management API
    print("\n4. Testing Fee Management API:")
    status, res = send_request("POST", "/api/fees", {"student_id": 1, "amount": 6000.00, "due_date": "2026-08-15"})
    print(f"   Create Fee -> Status: {status} | Res: {res}")
    assert status == 201, "Create Fee failed"
    status, res = send_request("POST", "/api/fees/1/pay", {})
    print(f"   Pay Fee -> Status: {status} | Res: {res}")
    assert status == 200 and res['fee']['status'] == 'Paid', "Mark paid failed"

    # 5. Test Complaint Management API
    print("\n5. Testing Complaint Management API:")
    status, res = send_request("POST", "/api/complaints", {"student_id": 1, "title": "Water Issue", "description": "No hot water in bathroom."})
    print(f"   Submit Complaint -> Status: {status} | Res: {res}")
    assert status == 201, "Submit complaint failed"
    status, res = send_request("PUT", "/api/complaints/1/status", {"status": "In Progress"})
    print(f"   Update Complaint Status -> Status: {status} | Res: {res}")
    assert status == 200 and res['complaint']['status'] == 'In Progress', "Update status failed"

    # 6. Test Visitor Management API
    print("\n6. Testing Visitor Management API:")
    # Valid mobile
    status, res = send_request("POST", "/api/visitors", {"student_id": 1, "name": "Alice Doe", "relationship": "Mother", "phone": "9876543210"})
    print(f"   Register Visitor -> Status: {status} | Res: {res}")
    assert status == 201, "Register visitor failed"
    # Invalid mobile (9 digits)
    status, res = send_request("POST", "/api/visitors", {"student_id": 1, "name": "Bob Doe", "relationship": "Friend", "phone": "987654321"})
    print(f"   Register Visitor (Bad Mobile) -> Status: {status} | Res: {res}")
    assert status == 400, "Mobile number validation failed"
    # Checkout visitor
    status, res = send_request("POST", "/api/visitors/1/checkout", {})
    print(f"   Check out Visitor -> Status: {status} | Res: {res}")
    assert status == 200 and res['visitor']['check_out_time'] is not None, "Checkout visitor failed"

    # 7. Test Admin Management API
    print("\n7. Testing Admin Management APIs:")
    status, res = send_request("POST", "/api/admin/login", {"email": "admin@test.com", "password": "admin123"})
    print(f"   Admin Login -> Status: {status} | Res: {res}")
    assert status == 200, "Admin login failed"
    
    # 8. Test Dashboard API
    print("\n8. Testing Dashboard API:")
    status, res = send_request("GET", "/api/admin/dashboard")
    print(f"   Admin Dashboard Metrics -> Status: {status} | Res: {res}")
    assert status == 200, "Dashboard fetch failed"
    db_metrics = res.get('dashboard', {})
    print(f"   Verified Metrics: {db_metrics}")
    assert db_metrics['total_students'] == 2, "Dashboard students count mismatch"
    assert db_metrics['total_rooms'] == 2, "Dashboard rooms count mismatch"

    print("\n=========================================")
    print("      ALL BACKEND API TESTS PASSED!      ")
    print("=========================================")

if __name__ == "__main__":
    seed_database()
    run_tests()
