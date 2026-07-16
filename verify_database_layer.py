import datetime
from app import create_app, db
from sqlalchemy import inspect
from app.models.admin import Admin
from app.models.student import Student
from app.models.room import Room
from app.models.room_allocation import RoomAllocation
from app.models.fee import Fee
from app.models.complaint import Complaint
from app.models.visitor import Visitor

def run_verification():
    print("=========================================")
    print("      VERIFYING DATABASE LAYER SCHEMA     ")
    print("=========================================\n")

    app = create_app('development')
    
    with app.app_context():
        # Step 1: Recreate tables to apply the latest schemas
        print("1. Re-creating all tables...")
        try:
            db.drop_all()
            db.create_all()
            print("Status: SUCCESS (Tables recreated successfully)\n")
        except Exception as e:
            print(f"Status: FAILED (Error recreating tables: {e})\n")
            return

        # Step 2: Inspect Database using SQLAlchemy Reflection
        print("2. Inspecting MySQL database tables...")
        inspector = inspect(db.engine)
        existing_tables = inspector.get_table_names()
        print(f"Detected Tables: {existing_tables}")
        
        required_tables = ['admins', 'students', 'rooms', 'room_allocations', 'fees', 'complaints', 'visitors']
        missing_tables = [table for table in required_tables if table not in existing_tables]
        
        if missing_tables:
            print(f"Status: FAILED (Missing tables: {missing_tables})\n")
            return
        else:
            print("Status: SUCCESS (All 7 required tables exist!)\n")

        # Step 3: Verify Foreign Key Relationships
        print("3. Verifying Foreign Key Constraints...")
        has_fk_error = False
        for table in ['room_allocations', 'fees', 'complaints', 'visitors']:
            fks = inspector.get_foreign_keys(table)
            print(f"Table '{table}' Foreign Keys: {fks}")
            if not fks:
                print(f"Error: Table '{table}' has no foreign keys configured!")
                has_fk_error = True
        
        if has_fk_error:
            print("Status: FAILED (Foreign Key missing errors found)\n")
            return
        else:
            print("Status: SUCCESS (All relationships defined in database schema)\n")

        # Step 4: Verify Schema Integrity via DB Operations
        print("4. Testing inserts and constraints...")
        try:
            # 4.1 Insert Admin
            admin = Admin(
                name="System Administrator",
                email="admin@hostel.com",
                password_hash="admin_hashed_password"
            )
            db.session.add(admin)

            # 4.2 Insert Student
            student = Student(
                name="John Doe",
                email="john.doe@example.com",
                phone="1234567890",
                password_hash="student_hashed_password"
            )
            db.session.add(student)

            # 4.3 Insert Room
            room = Room(
                room_number="101A",
                room_type="Double",
                capacity=2,
                occupancy=1,
                status="Available"
            )
            db.session.add(room)
            db.session.commit()
            print("-> Inserted Admin, Student, and Room successfully.")

            # 4.4 Insert Room Allocation
            allocation = RoomAllocation(
                student_id=student.id,
                room_id=room.id,
                allocation_date=datetime.date.today(),
                status="Active"
            )
            db.session.add(allocation)

            # 4.5 Insert Fee
            fee = Fee(
                student_id=student.id,
                amount=5000.00,
                due_date=datetime.date.today() + datetime.timedelta(days=30),
                status="Unpaid"
            )
            db.session.add(fee)

            # 4.6 Insert Complaint
            complaint = Complaint(
                student_id=student.id,
                title="WiFi Connection Issue",
                description="WiFi signal is too weak in Room 101A",
                status="Pending"
            )
            db.session.add(complaint)

            # 4.7 Insert Visitor
            visitor = Visitor(
                student_id=student.id,
                name="Robert Doe",
                relationship="Father",
                phone="9876543210",
                visit_date=datetime.date.today(),
                check_in_time=datetime.time(10, 0, 0),
                check_out_time=datetime.time(12, 0, 0)
            )
            db.session.add(visitor)
            
            db.session.commit()
            print("-> Inserted Allocation, Fee, Complaint, and Visitor successfully.")

            # 4.8 Verify cascading delete rule (ON DELETE CASCADE)
            print("\n5. Verifying ON DELETE CASCADE rule on Student...")
            db.session.delete(student)
            db.session.commit()
            
            # Check if student's allocations, fees, complaints, and visitors are automatically deleted
            alloc_count = RoomAllocation.query.filter_by(student_id=1).count()
            fee_count = Fee.query.filter_by(student_id=1).count()
            comp_count = Complaint.query.filter_by(student_id=1).count()
            vis_count = Visitor.query.filter_by(student_id=1).count()
            
            print(f"Remaining Allocations: {alloc_count}")
            print(f"Remaining Fees: {fee_count}")
            print(f"Remaining Complaints: {comp_count}")
            print(f"Remaining Visitors: {vis_count}")

            if alloc_count == 0 and fee_count == 0 and comp_count == 0 and vis_count == 0:
                print("Status: SUCCESS (Cascade delete working perfectly!)\n")
            else:
                print("Status: FAILED (Cascade delete did not remove dependent rows!)\n")
                return

            # 4.9 Verify ON DELETE RESTRICT on Room (should fail to delete if room has active allocations, but wait we deleted student first, so allocation is already cascade deleted. Let's add another student to test RESTRICT)
            print("6. Verifying ON DELETE RESTRICT rule on Room...")
            student2 = Student(
                name="Alice Smith",
                email="alice@example.com",
                phone="1122334455",
                password_hash="alice_hashed_password"
            )
            db.session.add(student2)
            db.session.commit()

            allocation2 = RoomAllocation(
                student_id=student2.id,
                room_id=room.id,
                allocation_date=datetime.date.today(),
                status="Active"
            )
            db.session.add(allocation2)
            db.session.commit()

            # Now try to delete the Room. It must raise an integrity error because of fk_allocations_room RESTRICT constraint!
            try:
                db.session.delete(room)
                db.session.commit()
                print("Status: FAILED (Room was deleted despite having active allocations!)")
            except Exception as e:
                db.session.rollback()
                print("Status: SUCCESS (Database prevented room deletion, RESTRICT constraint working!)")
                print(f"Details: {str(e)[:150]}...")
            
            # Cleanup test records
            db.session.delete(student2)
            db.session.delete(room)
            db.session.commit()
            print("\n-> Cleaned up all testing data.")

        except Exception as e:
            db.session.rollback()
            print(f"Status: FAILED (Database operation failed during validation: {e})\n")
            return

    print("\n=========================================")
    print("      DATABASE LAYER VERIFICATION PASSED ")
    print("=========================================")

if __name__ == "__main__":
    run_verification()
