import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

const students = [
  { name: 'Aisha Khan', room: 'B-112', status: 'Active', fee: 'Paid' },
  { name: 'Arjun Verma', room: 'A-204', status: 'Active', fee: 'Pending' },
  { name: 'Nidhi Rao', room: 'C-305', status: 'Inactive', fee: 'Paid' },
];

function StudentManagementPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Student Management" subtitle="Manage hostel residents" action={<button className="btn btn-primary">+ Add Student</button>} />
        <div className="content">
          <div className="card">
            <table className="table">
              <thead>
                <tr>
                  <th>Name</th>
                  <th>Room</th>
                  <th>Status</th>
                  <th>Fee</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {students.map((student) => (
                  <tr key={student.name}>
                    <td>{student.name}</td>
                    <td>{student.room}</td>
                    <td><span className={`badge ${student.status === 'Active' ? 'success' : 'warning'}`}>{student.status}</span></td>
                    <td>{student.fee}</td>
                    <td><button className="btn btn-secondary">View</button></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentManagementPage;
