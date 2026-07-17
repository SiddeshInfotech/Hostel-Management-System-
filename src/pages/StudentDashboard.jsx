import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentDashboard() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="Student Dashboard" subtitle="Personal hostel information" action={<button className="btn btn-secondary">Profile</button>} />
        <div className="content">
          <div className="card">
            <h3 style={{ marginTop: 0 }}>Welcome back, Aisha Khan</h3>
            <p className="muted">Here is a quick overview of your room, fees, and support requests.</p>
          </div>

          <div className="grid" style={{ gridTemplateColumns: 'repeat(2, minmax(0, 1fr))', marginTop: 20 }}>
            <div className="card">
              <h3 style={{ marginTop: 0 }}>Room Details</h3>
              <p><strong>Room:</strong> B-112</p>
              <p><strong>Floor:</strong> 2nd Floor</p>
              <p><strong>Bed:</strong> 2</p>
              <p><strong>Status:</strong> <span className="badge success">Occupied</span></p>
            </div>
            <div className="card">
              <h3 style={{ marginTop: 0 }}>Fee Status</h3>
              <p><strong>Total Fees:</strong> ₹24,000</p>
              <p><strong>Paid:</strong> ₹18,000</p>
              <p><strong>Pending:</strong> ₹6,000</p>
              <button className="btn btn-primary">Pay Now</button>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentDashboard;
