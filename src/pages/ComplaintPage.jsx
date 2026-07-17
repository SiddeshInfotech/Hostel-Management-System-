import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

const complaints = [
  { title: 'Water leakage', status: 'Resolved' },
  { title: 'Fan issue', status: 'Pending' },
  { title: 'Wi-Fi outage', status: 'In Progress' },
];

function ComplaintPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Complaints" subtitle="Resolve resident requests" action={<button className="btn btn-primary">+ New Complaint</button>} />
        <div className="content">
          <div className="grid" style={{ gridTemplateColumns: 'repeat(3, minmax(0, 1fr))' }}>
            {complaints.map((item) => (
              <div className="card" key={item.title}>
                <h3>{item.title}</h3>
                <p>Status: <span className={`badge ${item.status === 'Resolved' ? 'success' : item.status === 'Pending' ? 'warning' : 'danger'}`}>{item.status}</span></p>
                <button className="btn btn-secondary">Resolve</button>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}

export default ComplaintPage;
