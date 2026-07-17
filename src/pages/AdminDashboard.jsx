import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

const stats = [
  { title: 'Total Students', value: '248', change: '+12%' },
  { title: 'Total Rooms', value: '96', change: '+4%' },
  { title: 'Occupied Rooms', value: '81', change: '+8%' },
  { title: 'Available Rooms', value: '15', change: '-2%' },
];

function AdminDashboard() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Admin Dashboard" subtitle="Hostel overview and operations" action={<button className="btn btn-primary">+ New Entry</button>} />
        <div className="content">
          <div className="grid stats-grid">
            {stats.map((item) => (
              <div key={item.title} className="card stat-card">
                <div className="muted">{item.title}</div>
                <h3>{item.value}</h3>
                <div className="badge success">{item.change} this month</div>
              </div>
            ))}
          </div>

          <div className="grid chart-grid" style={{ marginTop: 20 }}>
            <div className="card">
              <h3 style={{ marginTop: 0 }}>Occupancy Trend</h3>
              <div className="chart-box chart-line">
                <div className="chart-bar" style={{ height: '55%' }} />
                <div className="chart-bar" style={{ height: '72%' }} />
                <div className="chart-bar" style={{ height: '82%' }} />
                <div className="chart-bar" style={{ height: '90%' }} />
                <div className="chart-bar" style={{ height: '76%' }} />
              </div>
            </div>
            <div className="card">
              <h3 style={{ marginTop: 0 }}>Room Status</h3>
              <div className="chart-box chart-pie">
                <div className="pie-core">81%</div>
              </div>
            </div>
          </div>

          <div className="grid" style={{ marginTop: 20, gridTemplateColumns: '1.4fr 1fr' }}>
            <div className="card">
              <h3 style={{ marginTop: 0 }}>Recent Activities</h3>
              <ul style={{ paddingLeft: 18, lineHeight: 1.8 }}>
                <li>Student Arjun Kumar allocated Room A-204</li>
                <li>Fee payment received from Priya Sharma</li>
                <li>Complaint resolved for room maintenance</li>
              </ul>
            </div>
            <div className="card">
              <h3 style={{ marginTop: 0 }}>Notifications</h3>
              <div className="row">
                <span className="badge warning">3 pending approvals</span>
                <span className="badge danger">2 overdue fees</span>
                <span className="badge success">5 visitors today</span>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default AdminDashboard;
