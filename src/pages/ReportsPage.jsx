import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function ReportsPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Reports" subtitle="Download insights" action={<button className="btn btn-primary">Export Excel</button>} />
        <div className="content">
          <div className="grid" style={{ gridTemplateColumns: 'repeat(2, minmax(0, 1fr))' }}>
            <div className="card">
              <h3>Monthly Report</h3>
              <p>Revenue and occupancy summary for the last 30 days.</p>
            </div>
            <div className="card">
              <h3>Student Report</h3>
              <p>Resident growth, activity, and stay trends.</p>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default ReportsPage;
